# Refactoring C++

Notes that only apply to C++. Models imitate old C++: manual memory,
hand-written loops and needless copies. A study of AI-written C++ in a
production codebase found most of its extra warnings in missed moves,
container access and include hygiene.

## Tools

- Build with `-Wall -Wextra -Werror` and the project's standard.
- Run the tests under `-fsanitize=address,undefined`.
- clang-tidy with the `performance-*`, `modernize-*` and
  `misc-include-cleaner` checks, on the changed files.

## Style

- **RAII for every resource.** Memory, files, locks and handles are
  owned by an object. No manual `lock()`/`unlock()` or `init()`/`cleanup()`
  pairs.
- **Values first.** Return by value. A parameter the function keeps is
  taken by value and moved into place.

## Patterns to remove

| Pattern | Replace with |
|---|---|
| `new`/`delete` | `std::make_unique`, a container, or a value |
| Hand-written loops for find, count, sort, transform, any/all | `<algorithm>` or ranges |
| Copying a value on its last use | `std::move`, or construct in place |
| `push_back(T(a, b))` | `emplace_back(a, b)` |
| `if (m.count(k)) ... m[k]`, or `find` then `insert` | one `find`; `try_emplace`; the `.second` of `insert` |
| `const std::string&` or `const std::vector<T>&` that is only read (C++17/20) | `std::string_view`, `std::span<const T>`, if the callee does not keep it |
| A `const std::string&` parameter copied inside | `std::string` by value, then `std::move` |
| Unused `#include`s, function bodies in headers | include what you use; definitions in the `.cpp`, or `inline` |
| `using namespace std;` | qualified names |
| `noexcept` on a function that can throw | drop `noexcept`; a throw there calls `std::terminate` |
| `std::unique_ptr<T>` as a map value, heap containers for a constant list | the value itself; `constexpr std::array<std::string_view, N>` |
| Temporary strings built to compare (`"<" + tag`, an uppercased copy) | `starts_with` (C++20), or compare `string_view`s |
| Conditions that are always true, re-checks after an early return, flags set to the value they already hold | delete them |
| Comments that call code "optimized" or "SIMD-friendly" | delete the claim, or benchmark it |
