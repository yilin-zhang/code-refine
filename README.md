# code-refine

An agent skill for refactoring and reviewing code so it reads like
strong human-written software. Passing tests are the floor. The skill
splits code refinement into focused, orthogonal dimensions so an agent
can drill into one concern at a time, or fan out parallel subagents for
a full codebase sweep.

## Dimensions

Each file under `dimensions/` defines what to look for, mechanical scan
entry points, and what to leave alone:

| File | Focus |
|---|---|
| `dimensions/architecture.md` | Module boundaries, state ownership, public API surface and extension points |
| `dimensions/defensiveness.md` | Redundant errors, swallowed failures, cross-layer re-checks and dead branches |
| `dimensions/simplicity.md` | Thin private helpers, dead code, duplicate work and unnecessary machinery |
| `dimensions/readability.md` | Naming, destructuring, idiomatic style and consistency |
| `dimensions/tests.md` | Retaining tests that protect data, contracts or silent breakage, and trimming the rest |
| `dimensions/prose.md` | Humanizing comments, docstrings, commits and docs |
| `dimensions/ui.md` | Optional guide for TUI and GUI code |

Language-specific patterns, outdated-API tables and helper scripts live
under `languages/` (`python`, `rust`, `bash`, `elisp`, `cpp`, `c`,
`ruby`).

## Install

Clone or symlink the repository into your agent's skills directory:

```
git clone https://github.com/yilin-zhang/code-refine ~/.claude/skills/code-refine
```

Other agents that read the Agent Skills format (Codex, OpenCode, pi,
Antigravity) work the same way with their own skills directory.

## Optional code screenshots

`scripts/codeshot.py` lays source files out in small-font columns and
renders them to PNG via macOS Quick Look (`qlmanage`), useful when you
want a quick visual overview of module shape. Highlighting rules live
in `languages/<lang>/codeshot_rules.py`.

## License

MIT
