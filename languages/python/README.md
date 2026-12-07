# Refactoring Python

Notes that apply only to Python. Good Python is short and flat, while
AI-written Python tends to pad code with defensive checks and ceremony.

## Tools

- Run the project's linter and formatter (such as `ruff`) and type
  checker (such as `mypy` or `pyright`) if configured, treating warnings
  as errors.
- Run `pytest` (or the project's test runner) after edits.

## Error and guard patterns

Search for `raise`, `assert`, `try`/`except`, `isinstance`, `hasattr`,
`getattr`, `d.get(`, `# noqa`, `# type: ignore`, `copy.deepcopy`,
`list(`, `str(`, and `set(`.

- Delete `try`/`except Exception` around code that cannot fail.
- Replace `try: import x` / `except ImportError` for required
  dependencies with plain `import`.
- Let failures raise (or `raise NewError(...) from e`) when an `except`
  block logs and returns `None`, `0`, `""`, `[]`, or fallback data.
- Replace `getattr(obj, "x", None)`, `hasattr`, and `d.get(k, default)`
  on required attributes or keys with `obj.x` and `d[k]`.
- Drop `isinstance` and `None` checks on internal data already
  validated at entry.
- Fix the cause behind `# noqa` or `# type: ignore` suppressions.
- Keep copies before in-place mutators such as `.sort()` when the caller
  owns the list.

## Idioms and structure

- Replace a single-implementation ABC, `Protocol`, or factory with the
  concrete class.
- Replace strategy classes plus a factory with a dict of functions.
- Replace cross-module `dict[str, Any]` bags with a dataclass or
  `NamedTuple` carrying only read fields.
- Replace raw tuple subscripts such as `row[3]` with unpacking or named
  fields.
- Delete docstrings that restate the function name, and drop
  `Args:`/`Returns:` blocks on small functions.
- Drop type hints on literals and obvious locals, keeping annotations on
  public signatures.
- Replace `append` loops and single-use intermediates with comprehensions
  or inlined expressions.
- Delete leftover debug `print` calls, or route kept diagnostics through
  `logging`.

## Outdated APIs

Check what the project's Python and library versions provide:

- Replace `typing.List`, `Dict`, `Optional`, and `Union` with
  `list[X]`, `dict[K, V]`, `X | None`, and `A | B` (Python 3.9+, 3.10+).
- Replace `os.path` string paths with `pathlib.Path`.
- Replace `datetime.utcnow()` (deprecated in 3.12) with
  `datetime.now(UTC)`.
- Replace `asyncio.get_event_loop()` with `asyncio.run(main())` to start
  a program, or `asyncio.get_running_loop()` inside a coroutine.
- Verify library APIs against the installed version to avoid removed
  methods such as pandas `DataFrame.append` or `.ix`.

## Tests

Using `mock.patch` on the project's own functions usually tests wiring.
Patch only external boundaries (network, clock, or filesystem), and use
`tmp_path` for temporary files.
