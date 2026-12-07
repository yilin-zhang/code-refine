# Highlighting rules for scripts/codeshot.py.
EXTENSIONS = (".rb", ".rake", ".gemspec")
COMMENT = "#"
KEYWORDS = r"\b(def|class|module|end|if|elsif|else|unless|case|when|while|until|for|do|return|yield|begin|rescue|ensure|raise|self|nil|true|false|and|or|not|then|require|require_relative|private|protected|attr_reader|attr_writer|attr_accessor)\b"
TYPES = r"\b([A-Z][A-Za-z0-9_]*)\b"
MACRO = r"((?<![:\w]):[a-z_]\w*[?!]?)"
# Ruby sets visibility per `private` section, so every definition is
# gold. Constants and attribute macros are green.
PRIMARY_DEF = r"^\s*(def|class|module)\s"
SECONDARY_DEF = r"^\s*[A-Z][A-Z0-9_]*\s*=|^\s*(attr_\w+|private|protected)\b"
ERR = r"\b(raise|rescue|ensure|fail)\b"
TEST = r"^\s*((RSpec\.)?describe|def\s+test_)\b"
