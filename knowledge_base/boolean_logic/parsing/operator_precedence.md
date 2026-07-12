# Boolean Operator Precedence Reference

## Overview
Operator precedence determines the order in which operators are evaluated when no parentheses are present. Higher precedence operators bind more tightly to their operands.

## Precedence Table (Highest to Lowest)

| Level | Operator | Symbol(s) | Associativity | Description |
|-------|----------|-----------|---------------|-------------|
| 6 (highest) | NOT | `¬`, `~`, `!` | Right-to-left | Logical negation (unary) |
| 5 | AND | `∧`, `&`, `&&`, `AND` | Left-to-right | Logical conjunction |
| 4 | NAND | `↑`, `NAND` | Left-to-right | Not-AND |
| 3 | XOR | `⊕`, `^`, `XOR` | Left-to-right | Exclusive OR |
| 2 | OR | `∨`, `\|`, `\|\|`, `OR` | Left-to-right | Logical disjunction |
| 1 | NOR | `↓`, `NOR` | Left-to-right | Not-OR |
| 0 | IMPLIES | `→`, `=>`, `IMPLIES` | Right-to-left | Material implication |
| -1 (lowest) | IFF / XNOR | `↔`, `<=>`, `IFF`, `XNOR` | Left-to-right | Biconditional / Equivalence |

## Detailed Rules

### Rule 1: Unary NOT has highest precedence
```
¬A ∧ B   ==>  (¬A) ∧ B       NOT binds to A only
¬A ∨ B   ==>  (¬A) ∨ B       NOT binds to A only
¬¬A      ==>  ¬(¬A)          Right-associative chaining
```

### Rule 2: AND before OR
```
A ∧ B ∨ C      ==>  (A ∧ B) ∨ C
A ∨ B ∧ C      ==>  A ∨ (B ∧ C)
A ∧ B ∨ C ∧ D  ==>  (A ∧ B) ∨ (C ∧ D)
```

### Rule 3: OR before IMPLIES
```
A ∨ B → C     ==>  (A ∨ B) → C
A → B ∨ C     ==>  A → (B ∨ C)
```

### Rule 4: IMPLIES is right-associative
```
A → B → C     ==>  A → (B → C)    NOT  (A → B) → C
```

### Rule 5: IFF has lowest precedence
```
A → B ↔ C → D   ==>  (A → B) ↔ (C → D)
A ∧ B ↔ B ∧ A   ==>  (A ∧ B) ↔ (B ∧ A)
```

## Parsing Examples

| Expression | Parsed As | Reason |
|------------|-----------|--------|
| `¬A ∧ B` | `(¬A) ∧ B` | NOT > AND |
| `A ∧ B ∨ C` | `(A ∧ B) ∨ C` | AND > OR |
| `A ∨ B → C` | `(A ∨ B) → C` | OR > IMPLIES |
| `A → B → C` | `A → (B → C)` | IMPLIES right-assoc |
| `¬A ∨ B ∧ ¬C` | `(¬A) ∨ (B ∧ (¬C))` | NOT > AND > OR |
| `A ↔ B ↔ C` | `(A ↔ B) ↔ C` | IFF left-assoc |
| `A ⊕ B ∧ C` | `A ⊕ (B ∧ C)` | AND > XOR |
| `A ∧ B ↑ C` | `(A ∧ B) ↑ C` | AND > NAND |

## Parenthesis Override
Parentheses always override precedence:
```
(A ∨ B) ∧ C   ==>  AND is applied AFTER OR (parentheses force it)
¬(A ∧ B)      ==>  NOT is applied to the WHOLE conjunction
```

## Numeric Precedence Values (for Parser Implementation)
```json
{
  "NOT":     6,
  "AND":     5,
  "NAND":    4,
  "XOR":     3,
  "OR":      2,
  "NOR":     1,
  "IMPLIES": 0,
  "IFF":    -1
}
```

## Common Mistakes to Avoid

1. **Treating IMPLIES as left-associative** — `A→B→C` means `A→(B→C)`, not `(A→B)→C`
2. **Forgetting NOT binds tightly** — `¬A∧B` is NOT `¬(A∧B)`
3. **Assuming XOR = OR precedence** — XOR has higher precedence than OR
4. **Mixing symbolic and word operators** — `A AND B OR C` follows same precedence as `A∧B∨C`

## Notes on Standard Variations
- Some textbooks place XOR at same level as OR — always check your reference
- NAND and NOR sometimes omitted in basic treatments
- Python uses `not > and > or` which matches standard boolean precedence
- C/C++ uses `! > && > ||` which matches standard boolean precedence
