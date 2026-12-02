# Refactoring Ruby

Notes that only apply to Ruby. Ruby reads like prose. A method is a short
paragraph whose lines read as sentences, and the names carry the
meaning. Models tend to write Ruby the way they write Java or Python, so
the rewrite is mostly back into Ruby.

## Tools

RuboCop with the project's config. Cops that catch AI habits:
`Lint/RescueException`, `Lint/SuppressedException`,
`Style/RescueStandardError`, `Lint/Debugger`, and in Rails
`Rails/SkipsModelValidations`.

## Style

- **Small methods with phrase names.** Ruby is the exception to inlining
  thin private helpers. A short private method earns its place when its
  name makes the caller read as a sentence (`return unless publishable?`).
  A method that only renames another is still noise.

| Pattern | Replace with |
|---|---|
| `if cond` / `return` / `end`, and nested `if`s | a guard clause: `return if cond` |
| `return` on the last line | the bare expression |
| `for`, index loops, an accumulator filled in `each` | `map`, `select`, `sum(&:price)`, `each_with_object`, `group_by`, `tally` |
| Hand-written getters | `attr_reader` |
| `"Total: " + total.to_s` | `"Total: #{total}"` |
| `rescue Exception`, or `rescue => e` that swallows | rescue the specific error class |
| `&.` or `\|\| default` on values that cannot be nil | the plain call; `fetch` for required keys |
| Leftover `binding.irb`, `byebug`, `pp` | delete them |

## Newer syntax

Models rarely produce syntax newer than their training data. Use these
when the project's Ruby version has them.

| Pattern | Replace with |
|---|---|
| `f(user: user)`, `{ user: user, id: id }` | `f(user:)`, `{ user:, id: }` (3.1) |
| `map { \|n\| n * 2 }` in a one-line block | `map { it * 2 }` (3.4) |
| `Struct.new` or a hand-written class for an immutable value | `Data.define(:x, :y)` (3.2) |
| A one-expression method spread over three lines | `def full_name = "#{first} #{last}"` (3.0) |

## Rails

Agents recall Rails' own APIs poorly and hand-roll what the framework
already has. Search the Rails guides for the job before writing it.

| Pattern | Replace with |
|---|---|
| A `before_validation` callback setting `SecureRandom` tokens | `has_secure_token` |
| A loop of `perform_later` | `ActiveJob.perform_all_later(jobs)` |
| A custom `validate` method comparing two attributes | `validates :ends_at, comparison: { greater_than: :starts_at }` |
| A `before_save` that strips or downcases | `normalizes :email, with: -> { it.strip.downcase }` |
| Hand-made signed tokens for password resets | `generates_token_for` |
| `association << record` in code that only reads | a plain array; `<<` saves the record |
| `update_columns`, `update_all`, `save(validate: false)` | `update`, unless skipping validations is the point, with a comment |
| Queries inside a loop | `includes` |

## Tests

Follow the project: Minitest or RSpec, never both.
