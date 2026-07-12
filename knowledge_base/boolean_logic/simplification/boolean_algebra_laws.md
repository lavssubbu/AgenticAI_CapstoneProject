# Boolean Algebra Laws & Simplification

## Overview
Boolean algebra simplification uses a set of axioms and derived laws to reduce complex expressions to simpler equivalent forms. The goal is to minimize the number of literals, operators, or gates in the expression.

---

## Complete Law Set

### Axioms (Postulates)
```
1.  A ∧ 0  = 0
2.  A ∨ 1  = 1
3.  A ∧ 1  = A          (Identity for AND)
4.  A ∨ 0  = A          (Identity for OR)
5.  A ∧ ¬A = 0          (Complement for AND)
6.  A ∨ ¬A = 1          (Complement for OR)
7.  A ∧ A  = A          (Idempotent)
8.  A ∨ A  = A          (Idempotent)
9.  ¬¬A    = A          (Double Negation)
```

### Derived Laws

**Commutativity**
```
A ∧ B = B ∧ A
A ∨ B = B ∨ A
```

**Associativity**
```
(A ∧ B) ∧ C = A ∧ (B ∧ C)
(A ∨ B) ∨ C = A ∨ (B ∨ C)
```

**Distributivity**
```
A ∧ (B ∨ C) = (A ∧ B) ∨ (A ∧ C)
A ∨ (B ∧ C) = (A ∨ B) ∧ (A ∨ C)
```

**Absorption**
```
A ∧ (A ∨ B) = A
A ∨ (A ∧ B) = A
```

**De Morgan's Laws**
```
¬(A ∧ B) = ¬A ∨ ¬B
¬(A ∨ B) = ¬A ∧ ¬B
```

**Consensus Theorem**
```
(A ∧ B) ∨ (¬A ∧ C) ∨ (B ∧ C) = (A ∧ B) ∨ (¬A ∧ C)
```
(The term B∧C is redundant when the other two terms are present)

---

## Simplification Algorithm

### Step 1: Eliminate IFF and IMPLIES
- Replace `A → B` with `¬A ∨ B`
- Replace `A ↔ B` with `(A ∧ B) ∨ (¬A ∧ ¬B)` or `(¬A ∨ B) ∧ (¬B ∨ A)`

### Step 2: Push Negations Inward (NNF)
- Apply De Morgan's: `¬(A ∧ B)` → `¬A ∨ ¬B`
- Apply De Morgan's: `¬(A ∨ B)` → `¬A ∧ ¬B`
- Apply Double Negation: `¬¬A` → `A`
- Result: Negation Normal Form (NNF) — negations only on literals

### Step 3: Apply Identity Laws
- Remove `A ∧ TRUE` → `A`
- Remove `A ∨ FALSE` → `A`
- Replace `A ∧ FALSE` → `FALSE`
- Replace `A ∨ TRUE` → `TRUE`

### Step 4: Apply Idempotent Laws
- Replace `A ∧ A` → `A`
- Replace `A ∨ A` → `A`

### Step 5: Apply Complement Laws
- Replace `A ∧ ¬A` → `FALSE`
- Replace `A ∨ ¬A` → `TRUE`

### Step 6: Apply Absorption
- Replace `A ∧ (A ∨ B)` → `A`
- Replace `A ∨ (A ∧ B)` → `A`

### Step 7: Apply Distributive Laws (expand or factor)
- Expand: `A ∧ (B ∨ C)` → `(A ∧ B) ∨ (A ∧ C)` (for CNF/DNF work)
- Factor: `(A ∧ B) ∨ (A ∧ C)` → `A ∧ (B ∨ C)` (to simplify)

### Step 8: Repeat Until No More Rules Apply

---

## Worked Simplification Examples

### Example 1: Apply Complement + Identity
```
Expression: (A ∧ ¬A) ∨ B
Step 1: A ∧ ¬A = FALSE      (Complement Law)
Step 2: FALSE ∨ B = B        (Identity Law)
Result: B
```

### Example 2: Absorption
```
Expression: A ∨ (A ∧ B ∧ C)
Step 1: A ∨ (A ∧ B ∧ C) = A  (Absorption: A ∨ (A ∧ X) = A)
Result: A
```

### Example 3: De Morgan's + Double Negation
```
Expression: ¬(¬A ∧ ¬B)
Step 1: Apply De Morgan's: ¬(¬A) ∨ ¬(¬B)
Step 2: Apply Double Negation: A ∨ B
Result: A ∨ B
```

### Example 4: Eliminate Implication + Simplify
```
Expression: A → (A ∨ B)
Step 1: Replace →: ¬A ∨ (A ∨ B)
Step 2: Associativity: (¬A ∨ A) ∨ B
Step 3: Complement: TRUE ∨ B
Step 4: Null Law: TRUE
Result: TRUE   (This is a tautology!)
```

### Example 5: Distributive + Complement
```
Expression: (A ∨ B) ∧ (A ∨ ¬B)
Step 1: Distribute OR over AND: A ∨ (B ∧ ¬B)
Step 2: Complement: A ∨ FALSE
Step 3: Identity: A
Result: A
```

### Example 6: Complex Simplification
```
Expression: (A ∧ B) ∨ (A ∧ ¬B) ∨ (¬A ∧ B)
Step 1: Factor first two terms: A ∧ (B ∨ ¬B)
Step 2: Complement: A ∧ TRUE
Step 3: Identity: A
Result: A ∨ (¬A ∧ B)
Step 4: Apply simplification: A ∨ B
Result: A ∨ B
```

### Example 7: Consensus Theorem
```
Expression: (A ∧ B) ∨ (¬A ∧ C) ∨ (B ∧ C)
Step 1: Identify consensus pattern
Step 2: B ∧ C is the consensus term (can be removed)
Result: (A ∧ B) ∨ (¬A ∧ C)
```

### Example 8: Implication Chain
```
Expression: (A → B) ∧ (B → C) → (A → C)
Step 1: Replace →: (¬A ∨ B) ∧ (¬B ∨ C) → (¬A ∨ C)
Step 2: Replace outer →: ¬[(¬A ∨ B) ∧ (¬B ∨ C)] ∨ (¬A ∨ C)
Step 3: De Morgan: [¬(¬A ∨ B) ∨ ¬(¬B ∨ C)] ∨ (¬A ∨ C)
Step 4: De Morgan inner: [(A ∧ ¬B) ∨ (B ∧ ¬C)] ∨ (¬A ∨ C)
... (evaluates to TRUE — this is the Hypothetical Syllogism tautology)
Result: TRUE
```

---

## Heuristics for Efficient Simplification

| Heuristic | When to Apply |
|-----------|--------------|
| Look for complementary pairs `X ∧ ¬X` | Immediately — reduces to FALSE |
| Look for tautological pairs `X ∨ ¬X` | Immediately — reduces to TRUE |
| Factor common subterms | When same literal appears in multiple terms |
| Apply absorption first | Before expanding — saves work |
| Eliminate redundant terms via consensus | After initial simplification |
| Convert to NNF before other steps | Always helpful as first step |
