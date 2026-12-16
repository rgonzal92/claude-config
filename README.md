# claude-config

Claude Code user config for my work laptop.

| Path | Installs to | What |
|---|---|---|
| `CLAUDE.md` | `~/.claude/CLAUDE.md` | Global instructions |
| `agents/*.md` | `~/.claude/agents/` | Subagent definitions (Bedrock-available models) |

## Setup

Run these commands from the repo root.

```sh
git pull
mkdir -p ~/.claude/agents
cp CLAUDE.md ~/.claude/
cp agents/*.md ~/.claude/agents/
```

`cp` overwrites the installed `CLAUDE.md` and agent files with the repo's copies.
