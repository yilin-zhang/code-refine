# Refactoring Python

Notes that only apply to Python. Good Python is short and flat. Most of
what makes AI-written Python long is defensive code and ceremony.

## Defensive code

| Pattern | Replace with |
|---|---|
| `try`/`except Exception` around code that cannot fail | delete the `try` |
| `try: import x` / `except ImportError` for a required dependency | a plain `import` |
| `except ...:` that logs and returns `None`, `0`, `""` or `[]` | let it raise, or `raise NewError(...) from e` |
| A fallback that runs a simpler algorithm or placeholder data when the real path fails | the requested code, with no fallback |
| `getattr(obj, "x", None)`, `hasattr`, `d.get(k, default)` on attributes and keys that must exist | `obj.x`, `d[k]`, so a broken invariant fails loudly |
| `isinstance`, `None` and column checks on data your own code produced | nothing; check once where input enters |
| `# noqa` or `# type: ignore` to quiet a warning | fix the cause |

## Ceremony

| Pattern | Replace with |
|---|---|
| An ABC or `Protocol` with one implementation, a factory that always returns one type | the concrete class |
| Strategy classes plus a factory | a dict of functions |
| A `dict[str, Any]` return bag padded with unread or derivable keys (`{"ok": True, "items": xs, "count": len(xs)}`) | the plain value, a small tuple, or a dataclass holding only what callers read |
| Docstrings that restate the name, `Args:`/`Returns:` blocks on small functions | delete them, or one line of why |
| Type hints on literals and obvious locals | drop them; annotate public signatures |
| A list built with `append` in a loop, intermediate variables used once | a comprehension, the expression inlined |
| `print` left from debugging | delete it; `logging` for diagnostics that stay |

## Outdated knowledge

Models learned Python from years of older code. Check what the project's
Python and library versions offer.

| Pattern | Replace with |
|---|---|
| `typing.List`, `Dict`, `Optional`, `Union` (3.9+, 3.10+) | `list[X]`, `dict[K, V]`, `X \| None`, `A \| B` |
| `os.path` string handling | `pathlib.Path` |
| `datetime.utcnow()`, deprecated in 3.12 | `datetime.now(UTC)` |
| `asyncio.get_event_loop()` to start a program | `asyncio.run(main())`; `asyncio.get_running_loop()` inside a coroutine |
| Removed library APIs such as pandas `DataFrame.append` or `.ix` | the current API of the installed version |

## Tests

`mock.patch` on the project's own functions usually means the test
checks wiring. Patch the boundary: the network, the clock, the
filesystem (or use `tmp_path`).
