# Highlighting rules for scripts/codeshot.py.  `kw`, `types` and `macro`
# are applied to HTML-escaped text; the line patterns to the raw line.
EXTENSIONS = (".rs",)
COMMENT = "//"
KW = r"\b(pub|fn|struct|enum|impl|trait|mod|use|let|mut|match|if|else|for|while|loop|return|where|const|static|type|crate|super|self|Self|as|in|move|dyn|ref|unsafe|async|await)\b"
TYPES = r"\b([A-Z][A-Za-z0-9]+)\b"
MACRO = r"\b([a-z_]+!)"
DEFN = r"^\s*pub(\(crate\))?\s+(fn|struct|enum|trait)\b"
FDEF = r"^\s*fn\b"
ERR = r"map_err|Err\(|Error::"
TEST = r"^#\[cfg\(test\)\]"
