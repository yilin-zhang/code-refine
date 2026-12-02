# Refactoring Rust

Notes that only apply to Rust.

## Tools

- **Measure visibility.** Count `pub(super)`, `pub(crate)` and `pub`
  fields per module, before and after. What they cover matters more than
  their count.
- **Clippy** with `cargo clippy -- -D warnings`. It catches the
  mechanical habits (needless `return`, index loops, manual `map`, `?`,
  derivable `Default`, `&Vec<T>` parameters). The tables below list what
  it lets through.
- **Code screenshots.** `<skill>/scripts/codeshot.py` highlights `.rs`
  files. Public items are gold, private `fn`s green, error handling
  (`map_err`, `Err(`, `Error::`) red and the `#[cfg(test)]` section
  dimmed.

## Interfaces

- `pub` fields mean the parent maintains the child's invariants. Make
  them private and expose methods.
- Siblings calling each other through `super` usually means one `impl`
  was cut into files by size.
- A closed set of roles is an enum. Give it a method such as `.style()`
  or `.color()` so call sites stay short. The `.into()` calls it would
  take are no reason to keep strings.

## Patterns to remove

| Pattern | Replace with |
|---|---|
| `.clone()` to get past the borrow checker | restructure the borrows, or take `&T` |
| A function with an infallible signature that calls `.unwrap()`, `.expect()` or `panic!` on a recoverable failure | return `Result` and use `?` |
| `.unwrap_or_default()` or `.ok()` that turns an error into an empty value | handle or propagate the error |
| `String` or `&str` values compared against literals to pick behaviour | an enum or a newtype |
| `Arc<Mutex<_>>`, `Rc<RefCell<_>>` shared across the program, `static Mutex<RefCell<_>>` globals, `static mut` | one owner that lends `&mut` or passes values in; an atomic for a counter |
| Fields and constructors that nothing reads, kept quiet with `#[allow(dead_code)]` | wire them in or delete them |
| A lock taken per item inside a hot loop | take it once, or accumulate locally and merge |
| A trait with one implementation | the concrete type |

## Outdated knowledge

Models lag behind crates.io and recent Rust releases.

| Pattern | Replace with |
|---|---|
| A dependency typed into `Cargo.toml` by hand | `cargo add <crate>`, then check the APIs used against the resolved version's docs |
| `a.partial_cmp(b).unwrap()` on floats | `a.total_cmp(b)` (1.62) |
| `lazy_static!`, `once_cell::sync::Lazy` | `std::sync::LazyLock` (1.80) |
| `once_cell::sync::OnceCell` | `std::sync::OnceLock` (1.70) |

## Tests

Unit tests live inline, in a `#[cfg(test)] mod tests` at the end of the
module they test.
