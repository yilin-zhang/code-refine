# Highlighting rules for scripts/codeshot.py.  KW, TYPES and MACRO are
# applied to HTML-escaped text; the line patterns to the raw line.
EXTENSIONS = (".cc", ".cpp", ".cxx", ".hh", ".hpp", ".hxx")
COMMENT = ("//", "/*", "* ", "*/")
KW = r"(?<!#)\b(if|else|for|while|do|switch|case|default|return|break|continue|goto|struct|union|enum|typedef|static|extern|const|constexpr|volatile|inline|sizeof|class|namespace|template|typename|public|private|protected|virtual|override|final|new|delete|try|catch|throw|using|auto|nullptr|this|operator|noexcept)\b"
TYPES = r"\b(void|char|short|int|long|float|double|signed|unsigned|bool|std|[a-z_][a-z0-9_]*_t|[A-Z][A-Za-z0-9]*[a-z][A-Za-z0-9]*)\b"
MACRO = r"(^\s*#\s*[a-z]+|\b[A-Z][A-Z0-9_]{2,}\b)"
# Gold: class definitions and non-static functions at column 0, including
# out-of-line methods.  Access sections are not tracked per line.
DEFN = r"^(class|struct)\s+\w+[^;]*$|^(?!static\b|typedef\b|enum\b|union\b|return\b|namespace\b|template\b|using\b)[A-Za-z_][\w\s*&:<>,]*\b[\w~]+\s*\([^;]*$"
FDEF = r"^static\b.*\(|^(enum|union|typedef|using|namespace|template)\b|^#\s*define\b"
ERR = r"\b(throw|catch|try|abort|perror|errno)\b|std::cerr"
TEST = r"^(TEST|TEST_F|TEST_P|TEST_CASE|SCENARIO)\s*\("
