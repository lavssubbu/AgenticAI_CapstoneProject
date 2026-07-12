# Truth Table Generation Algorithm

## Overview
A truth table is a mathematical table used to determine if a compound boolean expression is true or false for every possible combination of input variable values. This document describes the algorithm for generating complete truth tables.

---

## Step-by-Step Algorithm

### Step 1: Extract Variables
1. Parse the expression into an AST
2. Traverse the AST and collect all unique variable names
3. Sort variables in canonical order (alphabetical by default, or order of first appearance)

**Example**: `A ∧ B ∨ ¬C`  →  Variables: `[A, B, C]`

### Step 2: Count Rows
- Number of rows = 2^n where n = number of variables
- For n=1: 2 rows; n=2: 4 rows; n=3: 8 rows; n=4: 16 rows

### Step 3: Generate Input Combinations
Use binary counting from 0 to 2^n - 1:
```
For n=3 variables [A, B, C]:
Row 0: A=0, B=0, C=0  (binary: 000)
Row 1: A=0, B=0, C=1  (binary: 001)
Row 2: A=0, B=1, C=0  (binary: 010)
Row 3: A=0, B=1, C=1  (binary: 011)
Row 4: A=1, B=0, C=0  (binary: 100)
Row 5: A=1, B=0, C=1  (binary: 101)
Row 6: A=1, B=1, C=0  (binary: 110)
Row 7: A=1, B=1, C=1  (binary: 111)
```

**Formula**: For variable at position i (0-indexed from left), its value in row r is:
```
value = (r >> (n - 1 - i)) & 1
```

### Step 4: Evaluate Expression for Each Row
1. For each row, create a variable assignment mapping: `{A: v0, B: v1, ..., Z: vk}`
2. Evaluate the AST recursively with this assignment
3. Record the result (0 or 1)

### Step 5: (Optional) Show Intermediate Subexpressions
For educational output, evaluate and display each subformula column:
```
A | B | C | ¬C | A∧B | A∧B∨¬C
0 | 0 | 0 |  1 |  0  |   1
0 | 0 | 1 |  0 |  0  |   0
...
```

---

## Recursive Evaluation Algorithm

```python
def evaluate(node, assignment):
    if isinstance(node, VariableNode):
        return assignment[node.name]
    
    elif isinstance(node, ConstantNode):
        return node.value  # True or False
    
    elif isinstance(node, UnaryNode):  # NOT
        return not evaluate(node.operand, assignment)
    
    elif isinstance(node, BinaryNode):
        left = evaluate(node.left, assignment)
        right = evaluate(node.right, assignment)
        
        if node.operator == 'AND':    return left and right
        if node.operator == 'OR':     return left or right
        if node.operator == 'XOR':    return left != right
        if node.operator == 'NAND':   return not (left and right)
        if node.operator == 'NOR':    return not (left or right)
        if node.operator == 'IMPLIES': return (not left) or right
        if node.operator == 'IFF':    return left == right
```

---

## Operator Truth Tables (Primitive)

### NOT (Unary)
| A | ¬A |
|---|----|
| 0 | 1  |
| 1 | 0  |

### AND
| A | B | A∧B |
|---|---|-----|
| 0 | 0 |  0  |
| 0 | 1 |  0  |
| 1 | 0 |  0  |
| 1 | 1 |  1  |

### OR
| A | B | A∨B |
|---|---|-----|
| 0 | 0 |  0  |
| 0 | 1 |  1  |
| 1 | 0 |  1  |
| 1 | 1 |  1  |

### XOR
| A | B | A⊕B |
|---|---|-----|
| 0 | 0 |  0  |
| 0 | 1 |  1  |
| 1 | 0 |  1  |
| 1 | 1 |  0  |

### NAND
| A | B | A↑B |
|---|---|-----|
| 0 | 0 |  1  |
| 0 | 1 |  1  |
| 1 | 0 |  1  |
| 1 | 1 |  0  |

### NOR
| A | B | A↓B |
|---|---|-----|
| 0 | 0 |  1  |
| 0 | 1 |  0  |
| 1 | 0 |  0  |
| 1 | 1 |  0  |

### IMPLIES (→)
| A | B | A→B |
|---|---|-----|
| 0 | 0 |  1  |
| 0 | 1 |  1  |
| 1 | 0 |  0  |
| 1 | 1 |  1  |

### IFF (↔)
| A | B | A↔B |
|---|---|-----|
| 0 | 0 |  1  |
| 0 | 1 |  0  |
| 1 | 0 |  0  |
| 1 | 1 |  1  |

---

## Special Cases

### Tautology Detection
- If ALL result values are 1 → expression is a **tautology** (always true)
- Example: `A ∨ ¬A` is a tautology

### Contradiction Detection  
- If ALL result values are 0 → expression is a **contradiction** (always false)
- Example: `A ∧ ¬A` is a contradiction

### Satisfiability
- If AT LEAST ONE result value is 1 → expression is **satisfiable**
- A satisfying assignment is one where the expression evaluates to 1

---

## Pseudocode (Complete Generation)

```
function generate_truth_table(expression_ast):
    variables = extract_variables(expression_ast)  // sorted list
    n = len(variables)
    rows = 2^n
    
    table = []
    for r in range(rows):
        assignment = {}
        for i, var in enumerate(variables):
            assignment[var] = (r >> (n - 1 - i)) & 1
        
        result = evaluate(expression_ast, assignment)
        table.append({**assignment, "result": result})
    
    return table

function extract_variables(node):
    if VariableNode: return {node.name}
    if ConstantNode: return {}
    if UnaryNode:  return extract_variables(node.operand)
    if BinaryNode: return extract_variables(node.left) | extract_variables(node.right)
```

---

## Performance Considerations

| Variables | Rows | Generation Time |
|-----------|------|----------------|
| 1 | 2 | Instant |
| 2 | 4 | Instant |
| 8 | 256 | Very fast |
| 16 | 65,536 | Fast |
| 20 | 1,048,576 | ~1s |
| 24 | 16,777,216 | ~15s |
| 30+ | 1 billion+ | Not feasible for full table |

For large variable counts (>20), use SAT solving instead of truth table enumeration.
