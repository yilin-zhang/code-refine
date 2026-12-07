# Refactoring Rust

Notes that apply only to Rust.

## Tools

- **Measure visibility.** Count `pub(super)`, `pub(crate)`, and `pub`
  fields per module before and after. What they expose matters more than
  the raw count.
- **Run Clippy.** Run `cargo clippy -- -D warnings` to catch mechanical
  habits (needless `return`, index loops, manual `map`, `?`, derivable
  `Default`, `&Vec<T>` parameters).
- **Add dependencies with `cargo add <crate>`.** Verify crate APIs
  against the resolved version's docs.

## Error and guard patterns

Search for `panic!`, `.unwrap()`, `.expect()`, `.ok()`, `.unwrap_or`,
`.clone()`, and `#[allow(dead_code)]`.

- Return `Result` and propagate with `?` whenever an infallible function
  calls `.unwrap()`, `.expect()`, or `panic!` on a recoverable failure.
- Handle or propagate errors when `.unwrap_or_default()` or `.ok()`
  silently turns an error into an empty value.
- Restructure borrows or accept `&T` when `.clone()` exists only to
  appease the borrow checker.
- Wire in or delete unused fields and constructors silenced with
  `#[allow(dead_code)]`.

## Idioms and structure

- Merge sibling modules that reach through `super` when they only split
  one `impl` across files by size.
- Model closed sets of states or kinds as an enum or newtype with
  methods so string-literal dispatch disappears.
- Replace widely shared `Arc<Mutex<_>>`, `Rc<RefCell<_>>`, or
  `static mut` with one owner lending `&mut` or passing values, or an
  atomic for a counter.
- Avoid taking a lock per item in a hot loop. Take it once, or
  accumulate locally and merge.
- Replace a trait with one implementation with the concrete type.

## Outdated APIs

Check the target Rust toolchain:

- Replace `a.partial_cmp(b).unwrap()` on floats with `a.total_cmp(b)`
  (Rust 1.62).
- Replace `once_cell::sync::OnceCell` with `std::sync::OnceLock`
  (Rust 1.70).
- Replace `lazy_static!` and `once_cell::sync::Lazy` with
  `std::sync::LazyLock` (Rust 1.80).

## Tests

Unit tests live inline inside a `#[cfg(test)] mod tests` block at the
end of the module they test.
