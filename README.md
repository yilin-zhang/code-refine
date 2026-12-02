# code-refine

An agent skill for refactoring and reviewing code that an AI wrote, or
that should not read as if one did. Passing tests are the floor. The
skill checks the design, whether the tests are honest and whether the
wording is plain.

It covers:

- design review and refactoring (`references/design.md`, `method.md`)
- tests that protect data or contracts, and trimming the ones that don't
  (`references/tests.md`)
- comments, docstrings and docs that sound AI-written
  (`references/wording.md`)
- judging whether code reads as AI-written (`references/ai-signals.md`)
- language notes on habits and knowledge gaps models show in Python,
  Ruby, Bash, C, C++, Rust and Emacs Lisp (`languages/`)

`workflow.md` is the author's working agreement: how a plan is written,
paced and committed. Edit or delete it to suit your own.

## Install

Clone or symlink the repository into your agent's skills directory:

```
git clone https://github.com/yilin-zhang/code-refine ~/.claude/skills/code-refine
```

Other agents that read the Agent Skills format (Codex, OpenCode, pi)
work the same way with their own skills directory.

## Code screenshots

`scripts/codeshot.py` lays source files out in small-font columns and
renders them to PNG, so the shape of a module is visible at a glance.
It uses macOS Quick Look (`qlmanage`) for the rendering. Highlighting
rules live in `languages/<lang>/codeshot_rules.py`; files in other
languages are laid out without highlighting.

## License

MIT
