# Refactoring Ruby

Notes that apply only to Ruby. AI-written Ruby often reads like Java or
Python, so cleanup focuses on idiomatic methods and blocks.

## Tools

Run RuboCop with the project's config. Cops that catch common AI habits
include `Lint/RescueException`, `Lint/SuppressedException`,
`Style/RescueStandardError`, `Lint/Debugger`, and (in Rails)
`Rails/SkipsModelValidations`.

## Error and guard patterns

Search for `rescue`, `&.`, `||`, `binding.irb`, `byebug`, and `pp`.

- Rescue the specific error class when `rescue Exception` or bare
  `rescue => e` swallows failures.
- Drop `&.` and `|| default` on values that cannot be nil, and use
  `fetch` for required keys.
- Delete leftover `binding.irb`, `byebug`, and `pp` calls.

## Idioms and structure

- **Keep small phrase-named methods.** Ruby is an exception to inlining
  short private helpers when the name makes the caller read cleanly
  (`return unless publishable?`). A method that only renames another is
  still noise.
- Flatten nested `if` blocks with guard clauses (`return if cond`) and
  drop trailing `return` on the last line.
- Replace `for`, index loops, and `each` accumulators with `map`,
  `select`, `sum(&:price)`, `each_with_object`, `group_by`, or `tally`.
- Replace hand-written getters with `attr_reader`.
- Replace string concatenation with interpolation (`"Total: #{total}"`).

## Outdated APIs

Check the project's Ruby version and Rails guides before keeping older
forms or hand-rolling framework features:

- Use shorthand `f(user:)` and `{ user:, id: }` for matching keyword
  and hash values (Ruby 3.1).
- Use `it` in one-line blocks such as `map { it * 2 }` (Ruby 3.4).
- Use `Data.define(:x, :y)` for immutable value objects (Ruby 3.2).
- Use endless syntax (`def full_name = "#{first} #{last}"`) for
  one-expression methods (Ruby 3.0).
- Replace hand-rolled Rails token callbacks, range validators,
  normalization hooks, and signed reset tokens with `has_secure_token`,
  `validates :ends_at, comparison: { greater_than: :starts_at }`,
  `normalizes`, and `generates_token_for`.
- Replace Rails `perform_later` loops with `ActiveJob.perform_all_later`
  and queries inside loops with `includes`.
- Use plain arrays for read-only work (`<<` on an association persists
  the record), and use `update` unless skipping validations is intended
  and commented.

## Tests

Use the project's existing test runner (Minitest or RSpec) and keep one
runner per repo.
