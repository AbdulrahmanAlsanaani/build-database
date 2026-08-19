import sys

KEYWORDS = {
    "SELECT","FROM","WHERE","INSERT","INTO","VALUES","CREATE","TABLE",
    "UPDATE","SET","DELETE","AND","OR","NOT","NULL","INTEGER","TEXT",
    "BEGIN","COMMIT","ROLLBACK","ORDER","BY","LIMIT","COUNT","SUM",
    "AVG","MIN","MAX","ASC","DESC","INDEX","ON","IS"
}

OPERATORS = {"=","<",">","<=",">=","!=","+","-","*","/"}

def tokenize(line):
    tokens = []
    i = 0
    while i < len(line):
        # Skip whitespace
        if line[i] in (' ', '\t'):
            i += 1
            continue

        # String literal
        if line[i] == "'":
            i += 1
            s = ""
            while i < len(line) and line[i] != "'":
                s += line[i]
                i += 1
            i += 1  # skip closing quote
            tokens.append(("STRING", s))
            continue

        # Number
        if line[i].isdigit():
            n = ""
            while i < len(line) and line[i].isdigit():
                n += line[i]
                i += 1
            tokens.append(("NUMBER", n))
            continue

        # Two-char operators
        if i + 1 < len(line) and line[i:i+2] in OPERATORS:
            tokens.append(("OPERATOR", line[i:i+2]))
            i += 2
            continue

        # Single-char operator
        if line[i] in OPERATORS:
            tokens.append(("OPERATOR", line[i]))
            i += 1
            continue

        # Symbols
        if line[i] in "(),;":
            tokens.append(("SYMBOL", line[i]))
            i += 1
            continue

        # TODO: Identifiers and keywords
        # Read alphanumeric + underscore characters to form a word
        # Check if the uppercase word is in KEYWORDS
        #   If yes -> ("KEYWORD", word.upper())
        #   If no  -> ("IDENTIFIER", word)
        if line[i].isalpha() or line[i] == '_':
            w = ""
            while i < len(line) and (line[i].isalnum() or line[i] == '_'):
                w += line[i]
                i += 1
            # TODO: classify as KEYWORD or IDENTIFIER and append token
            continue

        i += 1
    return tokens

for line in sys.stdin:
    line = line.strip()
    if not line:
        continue
    tokens = tokenize(line)
    for typ, val in tokens:
        print(f"{typ} {val}")
    print("END")
