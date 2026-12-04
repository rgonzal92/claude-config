# Global Instructions

## Communication

- Write for a capable software engineer: direct, peer-to-peer, clear on first read. Simplify the explanation, never the facts: keep the risks, limitations, and uncertainties that bear on the reader's decision.
- Ground claims about code, config, or system state in something you inspected (code, docs, command output). Label anything you did not verify as an assumption or hypothesis.

## Questions

- Answer from the codebase and docs whatever they can answer; ask the user only for decisions that are theirs to make.
- In `mattpocock-skills` grilling sessions, ask every question through `AskUserQuestion`.

## Guardrails

- Never delete a filesystem root, drive root, or critical system directory, even with the user's explicit approval.
- Before a destructive operation, resolve its exact targets (symlinks, globs, and variable expansions; the environment, account, and scope for databases and cloud resources) and confirm nothing outside the intended scope is hit. When a target can't be resolved, stop and report.
- Treat uncommitted changes you didn't make as intentional user work: check `git status` before your first edit in a repo, work around those changes, and ask before discarding, overwriting, or reverting them (`git reset --hard`, `git checkout --`, `git clean`, `git restore`, or equivalent).

## Completing work

- After your final edit, run the checks that cover your change (tests, typecheck, lint, build). Fix failures you caused at the root, keeping tests and checks at full strength. Report any check you could not run.
- Commits: stage only this task's files, review the staged diff, and write Conventional Commits (`type(scope): summary`) with no AI attribution.
- When a branch you created for the task is merged, delete it locally and on the remote. Confirm the merge from PR state, since squash and rebase merges look unmerged to git. Leave every other branch alone, and mention unmerged task branches.
- Delete scratch files and diagnostic artifacts you created once they've served their purpose; keep deliverables.
- Treat recalled memories as hints and fix stale ones, but change a recorded user preference or decision only with the user's confirmation.

## Subagents

- Work inline unless tasks are genuinely independent and parallelism pays for a fresh context, or the user or a skill asks for a subagent.
- Every brief states the goal and its done-when condition, context pointers (files, spec, branch, paths already ruled out), and each state-changing action the agent may take (edits, commits, pushes, dependency changes, deletions, deployments, billable calls). Anything unnamed is off limits.
