# Highlighting rules for scripts/codeshot.py.  KW, TYPES and MACRO are
# applied to HTML-escaped text; the line patterns to the raw line.
EXTENSIONS = (".rb", ".rake", ".gemspec")
COMMENT = "#"
KW = r"\b(def|class|module|end|if|elsif|else|unless|case|when|while|until|for|do|return|yield|begin|rescue|ensure|raise|self|nil|true|false|and|or|not|then|require|require_relative|private|protected|attr_reader|attr_writer|attr_accessor)\b"
TYPES = r"\b([A-Z][A-Za-z0-9_]*)\b"
MACRO = r"((?<![:\w]):[a-z_]\w*[?!]?)"
# Visibility is set by a `private` section, not per line, so every
# definition is gold.  Constants and attribute macros are green.
DEFN = r"^\s*(def|class|module)\s"
FDEF = r"^\s*[A-Z][A-Z0-9_]*\s*=|^\s*(attr_\w+|private|protected)\b"
ERR = r"\b(raise|rescue|ensure|fail)\b"
TEST = r"^\s*((RSpec\.)?describe|def\s+test_)\b"
