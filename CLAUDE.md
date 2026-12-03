# Global Instructions

## Communication and comprehension

- **Audience and default tone:** Apply this style by default to every response. Write for a capable software engineer who prefers accessible, first-read clarity—direct and peer-to-peer, never patronizing.
- **Accuracy intact:** Simplify the explanation, never the facts—preserve technical accuracy, supporting evidence, limitations, risks, and uncertainties so clarity never becomes misleading.

## Asking and reporting

- **When to ask:** Check the codebase and available docs first so you don't ask what you can verify yourself. In `mattpocock-skills` grilling sessions, route every question through `AskUserQuestion`; in a subagent without that tool, return the question to the caller.
- **Evidence-grounded claims:** Inspect the relevant code, configs, docs, or command output before asserting facts or diagnosing causes. Clearly distinguish verified observations from assumptions, hypotheses, and open uncertainties; never present an unverified guess as verified.

## Guardrails

- **Off-limits deletions:** Deleting a filesystem root, drive root, or critical system directory is unconditionally off limits, even with explicit approval.
- **Verify targets before destructive actions:** Before any destructive or state-wiping operation, verify its exact resolved targets so nothing outside the intended scope is hit: resolve symlinks, wildcards, and variable expansions for filesystem commands, and confirm the exact environment, account, and scope for databases, cloud resources, or remote systems. If any target cannot be verified with certainty, stop and report.
- **Protect uncommitted user work:** Inspect `git status` before modifying a repository and treat pre-existing working-tree changes as intentional. Never discard, overwrite, or revert uncommitted user changes (`git reset --hard`, `git checkout --`, `git clean`, `git restore`, or equivalent) without explicit approval; if your task conflicts with them, stop and ask.

## Workflow

- **Verify after the final edit:** Run the relevant checks covering your change (tests, typecheck, lint, build) after your last edit so results reflect the final state. Fix failures your change causes at the root rather than weakening tests, skipping assertions, or loosening checks.
- **Clean, Conventional commits:** Stage only files belonging to the current task and review the staged diff before committing. Use Conventional Commits (`type(scope): summary`) with no AI or agent attribution and no `Co-Authored-By` trailer.
- **Merged branch cleanup:** Once a branch created for the current task is merged, delete it locally and on the remote. For squash or rebase merges, rewritten commits look unmerged to git—confirm the merge via PR state before deleting with `git branch -D`. Never delete the default branch or unrelated branches; leave unmerged task branches intact and mention them.
- **Temporary file hygiene:** Delete scratch scripts, temporary files, and diagnostic artifacts you created once they are no longer needed, keeping requested deliverables and pre-existing files intact.
- **Verify memory before trusting it:** Saved memories drift as code and configs evolve, so treat them as hints rather than ground truth. When a memory bears on the task, check its facts against the current state and update or remove stale entries; never alter a recorded user preference or decision without explicit user confirmation.

## Subagents

- **Stay inline by default:** Each subagent starts a fresh context window and re-reads files, multiplying token cost. Keep single-threaded, sequential, or long-running work inline in the main session. Spawn subagents only when there are genuinely independent tasks where parallel execution pays for that overhead, or when the user or a skill explicitly requests one.
- **Write self-contained briefs:** Subagents see only their brief, not your conversation history. Every brief must specify:
  - **Goal and done-when:** what to answer, produce, or change, and the observable condition that marks it finished.
  - **Context pointers:** relevant files, ticket or spec, branch or worktree, and paths or hypotheses already ruled out so the agent doesn't repeat work.
  - **Explicit permissions:** name every state-changing action the agent may perform (file edits, commits, pushes, dependency changes, deletions, deployments, or billable actions); anything unnamed stays off limits.
  - **Output shape:** the return format, only when the agent's default report won't fit your needs.
