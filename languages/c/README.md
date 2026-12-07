# Refactoring C

Notes that apply only to C. AI-written C fails in the opposite direction
from high-level languages by checking too little. Keep every check on
operations that can fail.

## Tools

- Build with `-Wall -Wextra -Werror`.
- Run tests under `-fsanitize=address,undefined` to catch memory errors
  that compiler warnings miss.

## Error and guard patterns

Search for `malloc`, `calloc`, `realloc`, `fopen`, `read`, `write`,
`strcpy`, `strcat`, `sprintf`, `strncpy`, `snprintf`, and `free`.

- Check the return value of every allocation, I/O, or library call and
  handle failure.
- Replace `malloc(n * size)` for computed or external `n` with
  `calloc(n, size)`, `reallocarray`, or an explicit overflow check.
- Replace `strcpy`, `strcat`, and `sprintf` into fixed buffers with
  `snprintf` and check its return value for truncation.
- Pass explicit buffer lengths to `snprintf` on `char *` parameters,
  because `sizeof` measures the pointer.
- Replace `strncpy` with a length check, `memcpy`, and an explicit NUL
  terminator, because `strncpy` omits NUL on truncation.
- Route cleanup through one exit label (`goto fail`) freeing resources
  in reverse order so error paths never leak.
- Validate pointers, lengths, and ranges at public API boundaries.

## Idioms and structure

- Prefer automatic or `static` storage over `malloc` for small,
  fixed-size, or short-lived objects.
- Delete leftover debug `printf` calls, or route kept diagnostics
  through the project's logger.
