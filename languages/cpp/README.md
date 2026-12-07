# Refactoring C++

Notes that apply only to C++. AI-written C++ often imitates older C++
with manual memory, hand-written loops, missed moves, and messy
includes.

## Tools

- Build with `-Wall -Wextra -Werror` and the project's C++ standard.
- Run tests under `-fsanitize=address,undefined`.
- Run `clang-tidy` with `performance-*`, `modernize-*`, and
  `misc-include-cleaner` on changed files.

## Error and guard patterns

Search for `noexcept`, `catch (...)`, raw `new`/`delete`, and manual
`lock()`/`unlock()` or `init()`/`cleanup()` pairs.

- Remove `noexcept` from any function that can throw, because throwing
  there invokes `std::terminate`.
- Own memory, files, locks, and handles with RAII objects to eliminate
  manual release calls on error paths.

## Idioms and structure

- **Transfer ownership by value.** Return owned values directly, and
  take stored parameters (such as `std::string`) by value then
  `std::move` them into place.
- Replace raw `new` and `delete` with `std::make_unique`, containers,
  or values.
- Replace `std::unique_ptr<T>` map values with plain values, and heap
  constant lists with `constexpr std::array<std::string_view, N>`.
- Replace hand-written search, count, sort, and transform loops with
  `<algorithm>` or ranges.
- Use `std::move` or construct in place on a value's last use, and
  prefer `emplace_back(a, b)` over `push_back(T(a, b))`.
- Replace double map lookups (`count`/`find` followed by `[]`/`insert`)
  with one `find`, `try_emplace`, or checking `insert`'s `.second`.
- Drop unused `#include`s and `using namespace std;`.
- Keep non-inline function definitions in `.cpp` files.

## Outdated APIs

Check the project's C++ standard:

- Replace read-only `const std::string&` and `const std::vector<T>&`
  parameters that are not stored with `std::string_view` and
  `std::span<const T>` (C++17/20).
- Replace temporary strings built for prefix checks (`"<" + tag`) with
  `starts_with` (C++20) or `std::string_view` comparisons.
