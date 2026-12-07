# Highlighting rules for scripts/codeshot.py.
EXTENSIONS = (".rs",)
COMMENT = "//"
KEYWORDS = r"\b(pub|fn|struct|enum|impl|trait|mod|use|let|mut|match|if|else|for|while|loop|return|where|const|static|type|crate|super|self|Self|as|in|move|dyn|ref|unsafe|async|await)\b"
TYPES = r"\b([A-Z][A-Za-z0-9]+)\b"
MACRO = r"\b([a-z_]+!)"
PRIMARY_DEF = r"^\s*pub(\(crate\))?\s+(fn|struct|enum|trait)\b"
SECONDARY_DEF = r"^\s*fn\b"
ERR = r"map_err|Err\(|Error::"
TEST = r"^#\[cfg\(test\)\]"
