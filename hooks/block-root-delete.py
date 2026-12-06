#!/usr/bin/env python3
"""PreToolUse hook: deny Bash commands that delete a filesystem root, drive root,
or critical system directory (or wipe its contents with `dir/*`).

shortcut: static parse of the command text; it can't see through eval, scripts,
xargs, or variables other than $HOME. Upgrade to a sandbox if that matters.
"""
import json
import os
import shlex
import subprocess
import sys

HOME = os.path.expanduser("~")
SYSTEM_DIRS = {
    "/", "/bin", "/boot", "/dev", "/etc", "/home", "/lib", "/lib32", "/lib64",
    "/mnt", "/media", "/opt", "/proc", "/root", "/run", "/sbin", "/srv",
    "/sys", "/usr", "/var", HOME,
}
DELETERS = {"rm", "rmdir", "shred", "unlink"}
PREFIXES = {"sudo", "doas", "env", "command", "nice", "nohup", "time", "busybox"}
SHELLS = {"sh", "bash", "zsh", "fish", "dash"}
SEPARATORS = {";", "&&", "||", "|", "&", "(", ")", "\n"}


def protected_dirs():
    dirs = set(SYSTEM_DIRS)
    try:  # drive roots: every mount backed by a real filesystem
        out = subprocess.run(["findmnt", "-rno", "TARGET", "--real"],
                             capture_output=True, text=True, timeout=5).stdout
        dirs.update(line for line in out.splitlines() if line)
    except Exception:
        pass
    return {os.path.normpath(d) for d in dirs}


def targets(arg, cwd):
    """Paths an argument deletes; `dir/*` counts as deleting dir."""
    for var in ("${HOME}", "$HOME"):
        arg = arg.replace(var, HOME)
    arg = os.path.expanduser(arg)
    while True:
        if arg in ("*", ".*"):
            arg = "."
        elif arg.endswith(("/*", "/.*")):
            arg = arg[:arg.rindex("/")] or "/"
        else:
            break
    path = os.path.normpath(os.path.join(cwd, arg))
    return {path, os.path.realpath(path)}


def segments(command):
    # a backslash-newline joins lines, as the shell does; any other newline ends a command
    lexer = shlex.shlex(command.replace("\\\n", ""), posix=True, punctuation_chars=";&|()\n")
    lexer.whitespace = " \t\r"
    lexer.whitespace_split = True
    seg = []
    for tok in lexer:
        if tok in SEPARATORS or set(tok) <= set(";&|()\n"):
            if seg:
                yield seg
            seg = []
        else:
            seg.append(tok)
    if seg:
        yield seg


def offending(command, cwd, protected, depth=0):
    for seg in segments(command):
        while seg and (os.path.basename(seg[0]) in PREFIXES or "=" in seg[0]):
            seg = seg[1:]
            while seg and seg[0].startswith("-"):  # sudo -u x style flags: best effort
                seg = seg[1:]
        if not seg:
            continue
        name, args = os.path.basename(seg[0]), seg[1:]
        if name in SHELLS and "-c" in args and depth < 3:
            i = args.index("-c")
            if i + 1 < len(args):
                hit = offending(args[i + 1], cwd, protected, depth + 1)
                if hit:
                    return hit
            continue
        if name in DELETERS:
            paths = [a for a in args if not a.startswith("-") or a == "-"]
        elif name == "find" and ("-delete" in args or "-exec" in args):
            paths = [a for a in args if not a.startswith(("-", "(", "!", "{"))][:1]
        else:
            continue
        for a in paths:
            hit = targets(a, cwd) & protected
            if hit:
                return f"{name} {a} -> {sorted(hit)[0]}"
    return None


def main():
    data = json.load(sys.stdin)
    command = data.get("tool_input", {}).get("command", "")
    cwd = data.get("cwd") or os.getcwd()
    try:
        hit = offending(command, cwd, protected_dirs())
    except ValueError:  # unbalanced quotes: bash would reject it too
        return
    if hit:
        print(json.dumps({"hookSpecificOutput": {
            "hookEventName": "PreToolUse",
            "permissionDecision": "deny",
            "permissionDecisionReason":
                f"Blocked: deletes a protected root/system directory ({hit}). "
                "This guardrail is unconditional; do not retry or work around it.",
        }}))


if __name__ == "__main__":
    main()
