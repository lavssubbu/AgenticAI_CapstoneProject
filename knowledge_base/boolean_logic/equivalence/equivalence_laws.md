# Logical Equivalence Laws Reference

## Overview
Two boolean expressions are logically equivalent if they produce identical truth table outputs for every possible combination of variable values. This is denoted as `P ≡ Q` or `P ↔ Q` (as a tautology).

---

## Fundamental Equivalence Laws

### 1. Identity Laws
```
A ∧ TRUE  ≡  A          (AND with true gives A)
A ∧ FALSE ≡  FALSE       (AND with false gives false)
A ∨ FALSE ≡  A          (OR with false gives A)
A ∨ TRUE  ≡  TRUE        (OR with true gives true)
```

### 2. Idempotent Laws
```
A ∧ A  ≡  A              (AND with itself)
A ∨ A  ≡  A              (OR with itself)
```

### 3. Complement Laws
```
A ∧ ¬A  ≡  FALSE         (Contradiction / Non-Contradiction Law)
A ∨ ¬A  ≡  TRUE          (Tautology / Excluded Middle)
¬TRUE   ≡  FALSE
¬FALSE  ≡  TRUE
```

### 4. Double Negation (Involution)
```
¬¬A  ≡  A                (Two negations cancel out)
¬¬¬A ≡  ¬A
```

### 5. Commutative Laws
```
A ∧ B  ≡  B ∧ A          (AND is commutative)
A ∨ B  ≡  B ∨ A          (OR is commutative)
A ⊕ B  ≡  B ⊕ A          (XOR is commutative)
A ↔ B  ≡  B ↔ A          (IFF is commutative)
```
> **Note**: IMPLIES is NOT commutative: `A → B ≢ B → A`

### 6. Associative Laws
```
(A ∧ B) ∧ C  ≡  A ∧ (B ∧ C)   (AND is associative)
(A ∨ B) ∨ C  ≡  A ∨ (B ∨ C)   (OR is associative)
(A ⊕ B) ⊕ C  ≡  A ⊕ (B ⊕ C)  (XOR is associative)
```

### 7. Distributive Laws
```
A ∧ (B ∨ C)  ≡  (A ∧ B) ∨ (A ∧ C)    (AND over OR)
A ∨ (B ∧ C)  ≡  (A ∨ B) ∧ (A ∨ C)    (OR over AND)
A ∧ (B ⊕ C)  ≡  (A ∧ B) ⊕ (A ∧ C)   (AND over XOR)
```

### 8. Absorption Laws
```
A ∧ (A ∨ B)  ≡  A                     (AND absorbs OR)
A ∨ (A ∧ B)  ≡  A                     (OR absorbs AND)
A ∨ (¬A ∧ B) ≡  A ∨ B                (Simplification)
A ∧ (¬A ∨ B) ≡  A ∧ B                (Simplification)
```

---

## De Morgan's Laws

```
¬(A ∧ B)  ≡  ¬A ∨ ¬B    (NOT of AND = OR of NOTs)
¬(A ∨ B)  ≡  ¬A ∧ ¬B    (NOT of OR = AND of NOTs)
```

### Extended De Morgan's (n-ary)
```
¬(A₁ ∧ A₂ ∧ ... ∧ Aₙ)  ≡  ¬A₁ ∨ ¬A₂ ∨ ... ∨ ¬Aₙ
¬(A₁ ∨ A₂ ∨ ... ∨ Aₙ)  ≡  ¬A₁ ∧ ¬A₂ ∧ ... ∧ ¬Aₙ
```

---

## Implication Equivalences

```
A → B         ≡  ¬A ∨ B             (Implication as Disjunction)
A → B         ≡  ¬B → ¬A           (Contrapositive)
¬(A → B)      ≡  A ∧ ¬B            (Negation of Implication)
A → B         ≡  ¬(A ∧ ¬B)         (Implication via NAND)
(A → B) ∧ A   entails B             (Modus Ponens — not equivalence)
(A → B) ∧ ¬B  entails ¬A           (Modus Tollens — not equivalence)
A → (B → C)   ≡  (A ∧ B) → C       (Exportation / Currying)
(A ∧ B) → C   ≡  A → (B → C)       (Importation)
```

---

## Biconditional Equivalences

```
A ↔ B    ≡  (A → B) ∧ (B → A)          (Definition of IFF)
A ↔ B    ≡  (A ∧ B) ∨ (¬A ∧ ¬B)        (IFF as conjunction)
A ↔ B    ≡  ¬(A ⊕ B)                    (IFF is NOT XOR)
A ↔ B    ≡  (¬A ∨ B) ∧ (¬B ∨ A)        (IFF in CNF)
¬(A ↔ B) ≡  A ⊕ B                       (Negation of IFF = XOR)
```

---

## XOR Equivalences

```
A ⊕ B    ≡  (A ∨ B) ∧ ¬(A ∧ B)          (XOR as OR minus AND)
A ⊕ B    ≡  (A ∧ ¬B) ∨ (¬A ∧ B)         (XOR as exclusive disjunction)
A ⊕ FALSE ≡  A
A ⊕ TRUE  ≡  ¬A
A ⊕ A     ≡  FALSE
A ⊕ ¬A    ≡  TRUE
```

---

## NAND / NOR Functional Completeness

### NAND-only representations
```
¬A       ≡  A ↑ A
A ∧ B    ≡  (A ↑ B) ↑ (A ↑ B)
A ∨ B    ≡  (A ↑ A) ↑ (B ↑ B)
```

### NOR-only representations
```
¬A       ≡  A ↓ A
A ∨ B    ≡  (A ↓ B) ↓ (A ↓ B)
A ∧ B    ≡  (A ↓ A) ↓ (B ↓ B)
```

---

## Proof of Equivalence Methods

### Method 1: Truth Table Comparison
1. Generate truth table for expression P
2. Generate truth table for expression Q
3. Compare result columns — if identical, P ≡ Q

### Method 2: Algebraic Reduction
1. Apply equivalence laws step by step to transform P into Q
2. Each step must use a known law
3. If P can be reduced to Q (or both to a common form), they are equivalent

### Method 3: Check P ↔ Q is a Tautology
1. Construct the biconditional `P ↔ Q`
2. If the truth table shows all 1s, P ≡ Q

---

## Common Equivalence Pitfalls

| Incorrect Assumption | Correct Fact |
|---------------------|-------------|
| `A → B ≡ B → A` | **FALSE** — converse is not equivalent |
| `¬(A → B) ≡ ¬A → ¬B` | **FALSE** — `¬(A→B) ≡ A ∧ ¬B` |
| `A ∧ (B ∨ C) ≡ A ∧ B ∨ C` | **FALSE** — precedence changes meaning |
| `A ⊕ B ≡ A ∨ B` | **FALSE** — XOR differs on (1,1) |
| `A ↔ B ≡ A → B` | **FALSE** — IFF requires both directions |
