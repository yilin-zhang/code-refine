# code-refine

A skill for cleaning up AI-written code. Passing tests is not enough
when the code is padded with speculative guards, dead abstractions,
bloated return dicts, hollow tests and wordy comments.

Each file under `dimensions/` covers one angle of a review, with
concrete things to grep for and rules on what to leave alone:

- `dimensions/architecture.md`: module boundaries, state ownership, public APIs
- `dimensions/defensiveness.md`: redundant errors, swallowed failures, phantom compatibility, pointless guards
- `dimensions/simplicity.md`: bloated return payloads, thin wrappers, dead code, duplicate work
- `dimensions/readability.md`: naming, destructuring, cross-file consistency
- `dimensions/tests.md`: keeping tests that catch real bugs and cutting the rest
- `dimensions/prose.md`: comments, docstrings, commits and docs
- `dimensions/ui.md`: optional checks for TUI and GUI code

For a small change, the agent loads one or two dimensions. For a bigger
cleanup, it can run one read-only subagent per dimension in parallel and
merge the findings.

Language notes and helper scripts live under `languages/` (Python, Rust,
Bash, Emacs Lisp, C++, C, Ruby).

## Install

Clone or symlink into your agent's skills directory:

```
git clone https://github.com/yilin-zhang/code-refine ~/.claude/skills/code-refine
```

Works with other tools that load the Agent Skills format (Codex,
OpenCode, pi, Antigravity).

## Code screenshots

`scripts/codeshot.py` renders source files into dense multi-column PNGs
using macOS Quick Look (`qlmanage`), handy for spotting lopsided files
at a glance. Language highlight rules live in
`languages/<lang>/codeshot_rules.py`.

## License

MIT
