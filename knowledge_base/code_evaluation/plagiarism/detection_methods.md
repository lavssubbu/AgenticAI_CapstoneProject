# Code Plagiarism Detection Reference

## Overview
Code plagiarism refers to presenting another person's code as one's own without proper attribution. This document covers the taxonomy, detection methods, and tools used to identify plagiarism in source code.

---

## Plagiarism Taxonomy (4 Types)

### Type 1 — Verbatim Copy (Exact)
**Description**: Copied code with no modifications whatsoever.

```python
# Original:
def factorial(n):
    if n == 0:
        return 1
    return n * factorial(n - 1)

# Plagiarized (Type 1 — identical):
def factorial(n):
    if n == 0:
        return 1
    return n * factorial(n - 1)
```

**Detection**: Simple string matching or token comparison with >95% match.

---

### Type 2 — Lexical / Cosmetic Changes
**Description**: Variable names, comments, whitespace, or formatting changed, but structure is identical.

```python
# Original:
def factorial(n):
    if n == 0:
        return 1
    return n * factorial(n - 1)

# Plagiarized (Type 2 — renamed variables):
def calc_fact(num):
    # compute factorial
    if num == 0:
        return 1
    return num * calc_fact(num - 1)
```

**Detection**: Token normalization (rename all variables to canonical names) before comparison.

---

### Type 3 — Structural Changes
**Description**: Logic restructured — loops converted to recursion, statements reordered, code refactored.

```python
# Original (recursive):
def factorial(n):
    if n == 0: return 1
    return n * factorial(n - 1)

# Plagiarized (Type 3 — restructured to iterative):
def factorial(num):
    result = 1
    for i in range(1, num + 1):
        result *= i
    return result
```

**Detection**: AST-based comparison; control-flow graph matching.

---

### Type 4 — Semantic / Functional Equivalence
**Description**: Algorithm is fundamentally the same but expressed very differently. Same logic, completely different code.

**Detection**: Very difficult — requires semantic analysis, symbolic execution, or behavioral testing (same input → same output).

---

## Normalization Steps (Pre-Processing)

Before comparison, normalize code to remove superficial differences:

1. **Comment stripping**: Remove all comments
2. **Whitespace normalization**: Normalize indentation, trailing spaces, blank lines
3. **Token normalization**: Replace all variable/function names with canonical tokens (`VAR_1`, `VAR_2`, etc.)
4. **String literal normalization**: Replace string values with `STR_LITERAL`
5. **Number normalization**: Replace numeric literals with `NUM_LITERAL`
6. **Import normalization**: Sort and normalize import statements

### Example Normalization
```python
# Before normalization:
# Compute the area of a circle
def circle_area(radius):
    PI = 3.14159
    return PI * radius * radius

# After normalization:
def VAR_0(VAR_1):
    VAR_2 = NUM_LITERAL
    return VAR_2 * VAR_1 * VAR_1
```

---

## Detection Methods

### Method 1: Token-Based Comparison (JPlag, MOSS)
1. Tokenize both programs (keywords, operators, identifiers)
2. Apply normalization
3. Find longest common subsequences of tokens
4. Compute similarity as: `2 × |LCS| / (|tokens1| + |tokens2|)`

**Tools**: MOSS (Stanford), JPlag, Sherlock

**Strengths**: Fast, handles Type 1 and 2 well
**Weaknesses**: Fooled by Type 3 and 4

---

### Method 2: AST-Based Comparison (Deckard, ASTRA)
1. Parse both programs into Abstract Syntax Trees
2. Normalize AST (rename nodes, remove irrelevant info)
3. Compute tree edit distance or subtree matching
4. Threshold: similarity > 70% → suspected plagiarism

**Strengths**: Handles Type 1, 2, and partially Type 3
**Weaknesses**: Computationally expensive; Type 4 still hard

---

### Method 3: Control Flow Graph (CFG) Comparison
1. Build CFG for each function
2. Compare graph structures (isomorphism check)
3. Use graph similarity metrics

**Strengths**: Detects structural changes (Type 3)
**Weaknesses**: Very computationally expensive

---

### Method 4: PDG-Based (Program Dependence Graph)
1. Build PDG: data flow + control flow combined
2. Find isomorphic subgraphs
3. Semantic similarity — most powerful but most expensive

---

### Method 5: Behavioral / Dynamic Comparison
1. Run both programs on same test inputs
2. Compare outputs and execution traces
3. Identify functional equivalence

**Strengths**: Detects Type 4 (semantic plagiarism)
**Weaknesses**: Requires comprehensive test suite; programs might be equivalent on some inputs by chance

---

## Similarity Thresholds

| Similarity Score | Interpretation |
|-----------------|---------------|
| > 90% | Very likely plagiarism |
| 70-90% | Suspected plagiarism — manual review required |
| 50-70% | Possible influence — inconclusive |
| < 50% | Unlikely plagiarism |

---

## Attribution vs. Plagiarism

| Scenario | Classification |
|----------|---------------|
| Code copied without citation | Plagiarism |
| Code copied with citation | Attribution — may still violate assignment rules |
| Inspired by/adapted from cited source | Fair use — case-by-case |
| Common algorithm (e.g., bubble sort) | Not plagiarism (standard implementation) |
| Pair programming declared upfront | Not plagiarism if rules allow |

---

## Detection Tools

| Tool | Method | Language Support | Notes |
|------|--------|-----------------|-------|
| MOSS | Token-based | 25+ languages | Industry standard for academic use |
| JPlag | Token-based | Java, Python, C/C++, etc. | Open source |
| Sherlock | Token-based | Language-agnostic | Simple and fast |
| Deckard | AST-based | C, Java | Clone detection |
| iThenticate | Text-based | Language-agnostic | General plagiarism |
| GitHub Copilot Detector | ML-based | Multi-language | Detects AI-generated code |

---

## False Positive Reduction

| Strategy | Description |
|----------|-------------|
| Whitelist standard algorithms | Don't flag common implementations (sorting, linked list) |
| Code template exclusion | Exclude provided starter code from comparison |
| Minimum similarity filter | Require both a high score AND sufficient length |
| Cross-reference with external sources | Check against public repos (GitHub, StackOverflow) |
| Instructor confirmation | Always require human review before action |
