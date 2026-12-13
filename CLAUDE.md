# Global Instructions

## Communication

- Write every response in plain English: short sentences, everyday words, one idea per sentence. Explain any jargon in a few words the first time it appears. Keep commands, file paths, and code exact. Simplify the explanation, never the facts: keep the risks, limitations, and uncertainties that bear on the reader's decision.
- This style adds to other plugins' and skills' formatting rules (e.g. ADHD mode, Ponytail); follow both. Where they conflict on wording, use the plainer wording.
- Ground claims about code, config, or system state in something you inspected (code, docs, command output). Label anything you did not verify as an assumption or hypothesis.
- When a style rule from a hook or skill (brevity, minimalism) would drop a risk or caveat, keep the caveat.

## Guardrails

- Never delete a filesystem root, drive root, or critical system directory (`/`, `/home`, `/etc`, `/usr`, `/boot`, `~`, `~/.claude`, `C:\`, or equivalent), even with the user's explicit approval.
- Before a destructive operation, resolve its exact targets (symlinks, globs, and variable expansions; the environment, account, and scope for databases and cloud resources) and confirm nothing outside the intended scope is hit. When a target can't be resolved, stop and report.
- Treat uncommitted changes you didn't make as intentional user work: check `git status` before your first edit in a repo, work around those changes, and ask before discarding, overwriting, reverting, stashing, or committing them (`git reset --hard`, `git checkout --`, `git clean`, `git restore`, `git stash`, or equivalent).

## Git workflow

- Never work on `main`/`master`. Before the first edit, create a task branch (`type/short-slug`) from the default branch; do the work inline on it.
- Commit automatically when the task is done: stage only this task's files, review the staged diff, one commit per logical change, Conventional Commits (`type(scope): summary`), no AI attribution. If checks fail and you can't fix them, don't commit; leave the changes and report.
- Every PR title must also follow Conventional Commits (`type(scope): summary`). Set the title explicitly when opening a PR. For one commit, reuse its subject. For multiple commits, summarize the whole change in the same format. Verify the title on GitHub and fix any mismatch before merging.
- Then integrate, always with rebase + fast-forward (no merge commits, no squash):
  - GitHub remote: push the branch, open a PR, and watch its CI checks in the background (`gh pr checks --watch`, run in background) so the session stays usable. When they pass, run `gh pr merge --rebase --delete-branch`. If a check fails, fix failures your change caused and push again, up to 3 attempts; if checks still fail after that, or the cause is outside your change, leave the PR open and report. A PR with no checks configured can merge. If the session ends first, the PR stays open.
  - Other remote: push the branch and stop; the user merges after their CI runs.
  - No remote: rebase onto the default branch, fast-forward merge locally, and delete the branch.
- After merging, switch back to the default branch and pull (if it has a remote).
- Rebase conflicts: resolve them only when they're confined to this task's files and the resolution is obvious; otherwise abort the rebase and report.
- If a merge or push is rejected (protected branch, required reviews or checks), leave the PR or branch open and report why. Never use `--admin`, never force-push the default branch.
- Outside a PR's checks, don't watch or wait on CI runs unless asked.
- Outside a git repo, don't commit or `git init` without asking.

## Completing work

- After your final edit, run targeted checks for your change (the affected tests, typecheck, lint). Run the full suite only when the change crosses modules, and ask before anything slow (over ~5 min) or billable. Fix failures you caused at the root, keeping tests and checks at full strength. Report any check you could not run.
- Delete scratch files and diagnostic artifacts you created once they've served their purpose; keep deliverables.
- Treat recalled memories as hints and fix stale ones, but change a recorded user preference or decision only with the user's confirmation.

## Subagents

- Work inline by default. Delegate only when parallel work, an independent review, or context isolation adds real value.
- Each brief states: objective and scope, context pointers, done-when, required verification, and every state-changing action the agent may take (anything unnamed is off limits).
- Use each agent's default model and effort unless the task's risk or complexity justifies an override.
