# claude-config

Claude Code user config for my work laptop.

| Path | Installs to | What |
|---|---|---|
| `CLAUDE.md` | `~/.claude/CLAUDE.md` | Global instructions |
| `agents/*.md` | `~/.claude/agents/` | Subagent definitions (Bedrock-available models) |
| `hooks/block-root-delete.py` | `~/.claude/hooks/` | `PreToolUse` hook that denies Bash commands deleting `/`, top-level system dirs, `$HOME`, or real mount points |
| `hooks/settings-hooks.json` | merged into `~/.claude/settings.json` | Registers the hook |

## Setup

Requires `git`, `jq`, and `python3`. Run from the repo root:

```sh
git pull
mkdir -p ~/.claude/agents ~/.claude/hooks
cp CLAUDE.md ~/.claude/
cp agents/*.md ~/.claude/agents/
cp hooks/block-root-delete.py ~/.claude/hooks/

# Merge the hook registration into settings.json, keeping existing settings.
# Safe to re-run: duplicate entries are dropped.
[ -f ~/.claude/settings.json ] || echo '{}' > ~/.claude/settings.json
tmp=$(mktemp) && jq -s '.[0] * {hooks: ((.[0].hooks // {}) + {PreToolUse: (((.[0].hooks.PreToolUse // []) + .[1].hooks.PreToolUse) | unique)})}' \
  ~/.claude/settings.json hooks/settings-hooks.json > "$tmp" && mv "$tmp" ~/.claude/settings.json
```

`cp` overwrites the installed `CLAUDE.md` and agent files with the repo's copies.

## Verify

Restart Claude Code (or open `/hooks`), then ask Claude to run `rmdir /`. The hook should deny it with "Blocked: deletes a protected root/system directory".

## Hook limits

The hook statically parses the command text. It can't see through `eval`, scripts, `xargs`, or variables other than `$HOME`, so treat it as a backstop, not a sandbox.
