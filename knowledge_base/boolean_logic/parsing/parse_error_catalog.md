# Boolean Expression Parse Error Catalog

## Overview
This document catalogs all common parse errors encountered during boolean expression parsing, with example inputs, error descriptions, and suggested fixes.

---

## Error Categories

### Category 1: Lexical Errors (Tokenizer Level)

#### ERR-L001: Unknown Symbol
- **Description**: A character or symbol that is not recognized as any valid token.
- **Example Input**: `A # B`
- **Error Message**: `Lexical error at position 3: Unknown symbol '#'`
- **Fix**: Remove the unrecognized symbol or replace with correct operator.

#### ERR-L002: Incomplete Arrow Operator
- **Description**: A `→` operator started but not completed.
- **Example Input**: `A - B` (intended `A -> B`)
- **Error Message**: `Lexical error: '-' is not a valid operator; did you mean '->'?`
- **Fix**: Use `->`, `=>`, or `→` for implication.

#### ERR-L003: Invalid Identifier
- **Description**: A variable name starts with a digit.
- **Example Input**: `1A AND B`
- **Error Message**: `Lexical error: Identifiers cannot start with a digit. Found '1A'`
- **Fix**: Rename variable to start with a letter (e.g., `A1`).

---

### Category 2: Structural Errors (Parser Level)

#### ERR-P001: Unbalanced Parentheses — Too Many Opening
- **Description**: More `(` than `)` in the expression.
- **Example Input**: `(A ∧ (B ∨ C)`
- **Error Message**: `Parse error: Unmatched '(' at position 1. Expected ')' before end of input.`
- **Fix**: Add the missing closing parenthesis: `(A ∧ (B ∨ C))`

#### ERR-P002: Unbalanced Parentheses — Too Many Closing
- **Description**: More `)` than `(` in the expression.
- **Example Input**: `A ∧ B) ∨ C`
- **Error Message**: `Parse error: Unexpected ')' at position 6. No matching '(' found.`
- **Fix**: Remove the extra `)` or add a matching `(`.

#### ERR-P003: Missing Operand — Operator Without Left Operand
- **Description**: A binary operator appears at the start of an expression or after another operator.
- **Example Input**: `∧ A ∨ B`
- **Error Message**: `Parse error at position 1: Binary operator '∧' requires a left operand.`
- **Fix**: Add a left-hand operand before the operator: `A ∧ A ∨ B`.

#### ERR-P004: Missing Operand — Operator Without Right Operand
- **Description**: A binary operator appears at the end of an expression.
- **Example Input**: `A ∧ B ∨`
- **Error Message**: `Parse error at position 8: Binary operator '∨' requires a right operand.`
- **Fix**: Add a right-hand operand after the operator: `A ∧ B ∨ C`.

#### ERR-P005: Double Binary Operator
- **Description**: Two binary operators appear consecutively.
- **Example Input**: `A ∧ ∨ B`
- **Error Message**: `Parse error at position 5: Unexpected operator '∨' after operator '∧'. Expected an operand.`
- **Fix**: Remove one operator: `A ∧ B` or `A ∨ B`.

#### ERR-P006: Missing Operator Between Operands
- **Description**: Two operands appear consecutively without an operator.
- **Example Input**: `A B ∨ C`
- **Error Message**: `Parse error at position 3: Expected an operator after 'A', but found variable 'B'.`
- **Fix**: Insert the appropriate operator: `A ∧ B ∨ C`.

#### ERR-P007: Empty Expression
- **Description**: The input is empty or contains only whitespace.
- **Example Input**: `` (empty string) or `   `
- **Error Message**: `Parse error: Empty expression. Expected a boolean expression.`
- **Fix**: Provide a valid boolean expression.

#### ERR-P008: Empty Parentheses
- **Description**: Parentheses with no expression inside.
- **Example Input**: `A ∧ ()`
- **Error Message**: `Parse error at position 5: Empty parentheses '()'. Expected an expression inside parentheses.`
- **Fix**: Add an expression inside: `A ∧ (B ∨ C)`.

---

### Category 3: Semantic Errors (Post-Parse Level)

#### ERR-S001: Reserved Word Used as Variable
- **Description**: A reserved keyword is used as a variable name.
- **Example Input**: `AND ∨ B` (intending AND as a variable)
- **Error Message**: `Semantic error: 'AND' is a reserved operator keyword and cannot be used as a variable name.`
- **Fix**: Rename the variable: `A ∨ B` or `AndVar ∨ B`.

#### ERR-S002: Constant in Operator Position
- **Description**: A constant (`TRUE`/`FALSE`) used where an operator is expected.
- **Example Input**: `A TRUE B`
- **Error Message**: `Semantic error: Constant 'TRUE' found in operator position between 'A' and 'B'. Expected an operator.`
- **Fix**: Use an explicit operator: `A ∧ TRUE ∧ B` or just `A ∧ B`.

#### ERR-S003: Tautology / Contradiction Warning (Optional)
- **Description**: Expression is trivially true or false (not an error, but a warning).
- **Example Input**: `A ∨ ¬A`
- **Warning Message**: `Semantic warning: Expression 'A ∨ ¬A' is a tautology (always TRUE).`

#### ERR-S004: Unused Variable Warning (Optional)
- **Description**: A variable is declared in scope but does not appear in the expression.
- **Warning Message**: `Semantic warning: Variable 'C' is in the variable set but does not appear in the expression.`

---

### Category 4: Precedence Confusion (Diagnostic Warnings)

#### WARN-PC001: Potentially Ambiguous Implication Chaining
- **Example Input**: `A → B → C`
- **Warning**: `Parsed as A → (B → C) due to right-associativity. Add parentheses to clarify intent.`

#### WARN-PC002: NOT Applied to Complex Subexpression
- **Example Input**: `¬A ∧ B` (when user might intend `¬(A ∧ B)`)
- **Warning**: `'¬' applies only to 'A'. If you meant to negate the whole conjunction, use '¬(A ∧ B)'.`

#### WARN-PC003: Mixed Symbolic and Word Operators
- **Example Input**: `A AND B ∨ C`
- **Warning**: `Mixed notation detected. Recommend using consistent notation (all symbolic or all word operators).`

---

## Error Recovery Strategies

| Strategy | Description | When to Use |
|----------|-------------|-------------|
| **Skip and Continue** | Skip the invalid token and continue parsing | Unrecognized symbols |
| **Insert Missing Token** | Insert assumed missing operator or parenthesis | Missing operators between operands |
| **Panic Mode** | Skip tokens until a synchronization point (`)`  or end) | Cascading errors |
| **Phrase-Level Recovery** | Replace incorrect portion with a valid parse | Double operators |

---

## Error Severity Levels

| Level | Code Prefix | Meaning |
|-------|-------------|---------|
| FATAL | ERR-L, ERR-P | Parsing cannot continue |
| ERROR | ERR-S | Parsing succeeded but expression is invalid |
| WARNING | WARN-PC | Expression parsed but may not match intent |
| INFO | INFO- | Informational diagnostic, expression is valid |
