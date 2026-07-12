# DNF (Disjunctive Normal Form) Rules and Conversion

## Definition
A formula is in **Disjunctive Normal Form (DNF)** if it is a **disjunction (OR) of terms**, where each term is a **conjunction (AND) of literals**, and a **literal** is either a variable or its negation.

```
DNF = Term₁ ∨ Term₂ ∨ ... ∨ Termₙ
Term = Literal₁ ∧ Literal₂ ∧ ... ∧ Literalₖ
Literal = Variable | ¬Variable
```

### Examples of DNF Formulas
```
A ∨ B                              // Two unit terms
(A ∧ B) ∨ (¬A ∧ C)                // Two 2-literal terms
(A ∧ B ∧ C) ∨ (¬A ∧ ¬B) ∨ C      // Mixed size terms
```

### Not in DNF
```
(A ∨ B) ∧ C            // AND of a disjunction (this is CNF, not DNF)
A ∨ (B ∧ (C ∨ D))     // OR inside a conjunction term
¬(A ∧ B)               // Negation of non-literal
```

---

## Conversion Algorithm: Any Formula → DNF

### Step 1: Eliminate Biconditionals (↔)
Replace `A ↔ B` with `(A → B) ∧ (B → A)`

### Step 2: Eliminate Implications (→)
Replace `A → B` with `¬A ∨ B`

### Step 3: Move Negations Inward (Negation Normal Form)
Apply De Morgan's Laws and Double Negation:
- `¬(A ∧ B)` → `¬A ∨ ¬B`
- `¬(A ∨ B)` → `¬A ∧ ¬B`
- `¬¬A` → `A`

### Step 4: Distribute AND over OR
Repeatedly apply the distributive law until no OR appears inside an AND:
- `A ∧ (B ∨ C)` → `(A ∧ B) ∨ (A ∧ C)`
- `(A ∨ B) ∧ C` → `(A ∧ C) ∨ (B ∧ C)`

### Step 5: Simplify (Optional)
- Remove duplicate literals in terms: `(A ∧ A ∧ B)` → `(A ∧ B)`
- Remove contradiction terms: `(A ∧ ¬A ∧ B)` → term is FALSE, remove it
- Remove duplicate terms

---

## Worked DNF Conversion Examples

### Example 1: Simple Implication
```
Original:     A → B
Step 2 (→):   ¬A ∨ B
DNF:          ¬A ∨ B       ✓ Already two unit terms
```

### Example 2: Biconditional
```
Original:     A ↔ B
Step 1 (↔):   (A → B) ∧ (B → A)
Step 2 (→):   (¬A ∨ B) ∧ (¬B ∨ A)
Step 4 (dist): A distributes over (¬A ∨ B):
              (¬A ∧ ¬B) ∨ (¬A ∧ A) ∨ (B ∧ ¬B) ∨ (B ∧ A)
Simplify:     (¬A ∧ ¬B) ∨ FALSE ∨ FALSE ∨ (A ∧ B)
DNF:          (¬A ∧ ¬B) ∨ (A ∧ B)   ✓
```

### Example 3: AND of Disjunctions
```
Original:     (A ∨ B) ∧ (C ∨ D)
Step 4 (dist): (A ∧ C) ∨ (A ∧ D) ∨ (B ∧ C) ∨ (B ∧ D)
DNF:          (A ∧ C) ∨ (A ∧ D) ∨ (B ∧ C) ∨ (B ∧ D)   ✓
```

### Example 4: Negated Disjunction
```
Original:     ¬(A ∨ B)
Step 3 (NNF): ¬A ∧ ¬B
DNF:          ¬A ∧ ¬B     ✓ Single conjunction term
```

### Example 5: Complex Formula
```
Original:     (A → B) ∨ (B → C)
Step 2 (→):   (¬A ∨ B) ∨ (¬B ∨ C)
DNF:          ¬A ∨ B ∨ ¬B ∨ C
Simplify:     ¬A ∨ TRUE ∨ C = TRUE  (tautology)
```

### Example 6: Three Variables
```
Original:     (A ∧ B) ∨ C
Step:         Already in DNF!
DNF:          (A ∧ B) ∨ C   ✓
```

### Example 7: Negated Conjunction
```
Original:     ¬(A ∧ (B ∨ C))
Step 3 (NNF): ¬A ∨ ¬(B ∨ C)
             ¬A ∨ (¬B ∧ ¬C)
DNF:         ¬A ∨ (¬B ∧ ¬C)   ✓
```

---

## DNF from Truth Table (Canonical DNF / Minterm Expansion)

Every boolean function can be expressed as a **canonical DNF** by taking the OR of all **minterms** where the function is TRUE.

### Minterm Definition
A **minterm** for n variables is a conjunction of all n literals (each variable appears exactly once, either positive or negated) that evaluates to TRUE for exactly one input combination.

| Row | A | B | C | Minterm |
|-----|---|---|---|---------|
| 0 | 0 | 0 | 0 | ¬A∧¬B∧¬C |
| 1 | 0 | 0 | 1 | ¬A∧¬B∧C |
| 2 | 0 | 1 | 0 | ¬A∧B∧¬C |
| 3 | 0 | 1 | 1 | ¬A∧B∧C |
| 4 | 1 | 0 | 0 | A∧¬B∧¬C |
| 5 | 1 | 0 | 1 | A∧¬B∧C |
| 6 | 1 | 1 | 0 | A∧B∧¬C |
| 7 | 1 | 1 | 1 | A∧B∧C |

### Canonical DNF Algorithm
```
function canonical_dnf(expression):
    table = generate_truth_table(expression)
    minterms = [row for row in table if row.result == 1]
    return OR of all minterms
```

### Example
Function f(A,B,C) = 1 for rows {1, 3, 5, 7} (when C=1):
```
Canonical DNF: (¬A∧¬B∧C) ∨ (¬A∧B∧C) ∨ (A∧¬B∧C) ∨ (A∧B∧C)
Simplified:   C   (since C=1 is the only condition)
```

---

## DNF vs CNF Comparison

| Aspect | DNF | CNF |
|--------|-----|-----|
| Structure | OR of ANDs | AND of ORs |
| Satisfiability | Easy (any term TRUE → SAT) | Hard |
| Validity (Tautology) | Hard | Easy (all clauses must have a tautological clause) |
| SAT Solver Input | Not directly used | Required format |
| Truth Table → | Minterm expansion | Maxterm expansion |
| Size | Can be exponential | Can be exponential |

---

## Properties of DNF

| Property | Description |
|----------|-------------|
| **Satisfiability Check** | SAT is easy for DNF: if any single term is consistent (no x∧¬x), formula is SAT |
| **Tautology Check** | Co-NP hard for DNF (exponential in worst case) |
| **From Truth Table** | OR of all minterms where output = 1 |
| **Minimal DNF** | Obtained via Karnaugh map or Quine-McCluskey |
| **Contradiction** | DNF is UNSAT iff every term contains a complementary pair |
