# CNF (Conjunctive Normal Form) Rules and Conversion

## Definition
A formula is in **Conjunctive Normal Form (CNF)** if it is a **conjunction (AND) of clauses**, where each clause is a **disjunction (OR) of literals**, and a **literal** is either a variable or its negation.

```
CNF = Clause₁ ∧ Clause₂ ∧ ... ∧ Clauseₙ
Clause = Literal₁ ∨ Literal₂ ∨ ... ∨ Literalₖ
Literal = Variable | ¬Variable
```

### Examples of CNF Formulas
```
A ∧ B                              // Two unit clauses
(A ∨ B) ∧ (¬A ∨ C)                // Two 2-literal clauses
(A ∨ B ∨ C) ∧ (¬A ∨ ¬B) ∧ C      // Mixed size clauses
```

### Not in CNF
```
A ∧ (B ∨ (C ∧ D))    // AND inside a disjunction clause
(A ∧ B) ∨ C           // OR of a conjunction (this is DNF, not CNF)
¬(A ∨ B)              // Negation of non-literal
```

---

## Conversion Algorithm: Any Formula → CNF

### Step 1: Eliminate Biconditionals (↔)
Replace `A ↔ B` with `(A → B) ∧ (B → A)`

### Step 2: Eliminate Implications (→)
Replace `A → B` with `¬A ∨ B`

### Step 3: Move Negations Inward (Negation Normal Form)
Apply De Morgan's Laws and Double Negation:
- `¬(A ∧ B)` → `¬A ∨ ¬B`
- `¬(A ∨ B)` → `¬A ∧ ¬B`
- `¬¬A` → `A`
- `¬TRUE` → `FALSE`
- `¬FALSE` → `TRUE`

Continue until negations only appear directly on variables.

### Step 4: Distribute OR over AND
Repeatedly apply the distributive law until no AND appears inside an OR:
- `A ∨ (B ∧ C)` → `(A ∨ B) ∧ (A ∨ C)`
- `(A ∧ B) ∨ C` → `(A ∨ C) ∧ (B ∨ C)`

### Step 5: Simplify (Optional)
- Remove duplicate literals in clauses: `(A ∨ A ∨ B)` → `(A ∨ B)`
- Remove tautological clauses: `(A ∨ ¬A ∨ B)` → entire clause is TRUE, remove it
- Remove duplicate clauses

---

## Worked CNF Conversion Examples

### Example 1: Simple Implication
```
Original:     A → B
Step 2 (→):   ¬A ∨ B
CNF:          (¬A ∨ B)      ✓ Already one clause
```

### Example 2: Biconditional
```
Original:     A ↔ B
Step 1 (↔):   (A → B) ∧ (B → A)
Step 2 (→):   (¬A ∨ B) ∧ (¬B ∨ A)
CNF:          (¬A ∨ B) ∧ (¬B ∨ A)   ✓
```

### Example 3: Negated Conjunction
```
Original:     ¬(A ∧ B) ∨ C
Step 3 (NNF): (¬A ∨ ¬B) ∨ C
CNF:          ¬A ∨ ¬B ∨ C            ✓ One clause
```

### Example 4: Distribution Required
```
Original:     A ∨ (B ∧ C)
Step 4 (dist): (A ∨ B) ∧ (A ∨ C)
CNF:          (A ∨ B) ∧ (A ∨ C)      ✓
```

### Example 5: Complex Formula
```
Original:     (A → B) ∧ (B → C)
Step 2 (→):   (¬A ∨ B) ∧ (¬B ∨ C)
CNF:          (¬A ∨ B) ∧ (¬B ∨ C)   ✓ Already in CNF
```

### Example 6: Double Implication Chain
```
Original:     A → (B ∧ C)
Step 2 (→):   ¬A ∨ (B ∧ C)
Step 4 (dist): (¬A ∨ B) ∧ (¬A ∨ C)
CNF:          (¬A ∨ B) ∧ (¬A ∨ C)   ✓
```

### Example 7: Nested Negation
```
Original:     ¬(A ∨ (B ∧ C))
Step 3 (NNF): ¬A ∧ ¬(B ∧ C)
             ¬A ∧ (¬B ∨ ¬C)
CNF:         ¬A ∧ (¬B ∨ ¬C)         ✓ (¬A is a unit clause)
```

---

## Tseitin Transformation

The direct distribution method can cause exponential blowup. Tseitin transformation creates a polynomial-size CNF by introducing auxiliary variables.

### Key Idea
For each subformula `φ`, introduce a new variable `tφ` with:
- `tφ ↔ φ` encoded in CNF

### Tseitin Encodings

| Subformula | Auxiliary Constraint (CNF clauses) |
|-----------|-----------------------------------|
| `t ↔ ¬A` | `(t ∨ A) ∧ (¬t ∨ ¬A)` |
| `t ↔ A ∧ B` | `(¬t ∨ A) ∧ (¬t ∨ B) ∧ (t ∨ ¬A ∨ ¬B)` |
| `t ↔ A ∨ B` | `(¬t ∨ A ∨ B) ∧ (t ∨ ¬A) ∧ (t ∨ ¬B)` |
| `t ↔ A → B` | Same as `t ↔ (¬A ∨ B)` |
| `t ↔ A ↔ B` | `(¬t ∨ ¬A ∨ B) ∧ (¬t ∨ A ∨ ¬B) ∧ (t ∨ A ∨ B) ∧ (t ∨ ¬A ∨ ¬B)` |

### Result
- Linear number of clauses
- Each clause has at most 3 literals (3-CNF)
- Equisatisfiable (same satisfying assignments on original variables)

---

## Properties of CNF

| Property | Description |
|----------|-------------|
| **Resolution** | CNF is the input format for resolution-based SAT solvers |
| **Unit Propagation** | CNF enables efficient unit clause propagation |
| **SAT Solvers** | All modern SAT solvers (DPLL, CDCL) require CNF input |
| **Clause Learning** | CDCL generates new CNF clauses during search |
| **Empty Clause** | `{}` = FALSE; presence means UNSAT |
| **Tautological Clause** | Contains `x ∨ ¬x`; can be removed |
