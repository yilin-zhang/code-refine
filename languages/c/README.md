# Refactoring C

Notes that only apply to C. AI-written C fails in the opposite direction
from other languages. It checks too little. Unchecked return values are
the most common weakness in studies of generated C, so do not trim
checks on anything that can fail.

## Tools

- Build with `-Wall -Wextra -Werror`.
- Run the tests under `-fsanitize=address,undefined`. Sanitizers catch
  memory errors in generated code that the compiler's warnings miss.

## Patterns to fix

| Pattern | Replace with |
|---|---|
| An unchecked `malloc`, `fopen`, `read`, `write` or library call | check the result and handle the failure |
| `malloc(n * size)` with a computed or external `n` | `calloc(n, size)`, `reallocarray`, or an explicit overflow check before multiplying |
| `strcpy`, `strcat` or `sprintf` into a fixed buffer | `snprintf`, and check its return value for truncation |
| `snprintf(dst, sizeof dst, ...)` where `dst` is a `char *` parameter | pass the buffer length; `sizeof` of a pointer is the pointer's size |
| `strncpy` used as a safe `strcpy` | check the length, then `memcpy` and write the NUL; `strncpy` leaves the string unterminated when the source is too long |
| `free` only on the success path | one cleanup label that every exit goes through (`goto fail`), freeing in reverse order |
| A public function that trusts its arguments | validate pointers, lengths and ranges where the API is entered |
| `malloc` for a small, fixed-size or short-lived object | an automatic or `static` variable |
| `printf` left from debugging | delete it, or use the project's logging |
