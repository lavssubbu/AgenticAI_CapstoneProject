# DPLL Algorithm — SAT Solving Reference

## Overview
The **Davis–Putnam–Logemann–Loveland (DPLL)** algorithm is a complete, backtracking-based search algorithm for deciding the satisfiability of propositional logic formulas in CNF. It is the foundation for all modern SAT solvers.

---

## Prerequisites
- Input must be in **CNF** (Conjunctive Normal Form)
- A **clause** is a disjunction of literals
- A **literal** is a variable or its negation
- A **unit clause** contains exactly one unassigned literal
- An **empty clause** `{}` represents FALSE (UNSAT signal)

---

## Algorithm Description

### Main DPLL Function
```
function DPLL(formula: CNF, assignment: {var: bool}) -> SAT | UNSAT:
    
    // Step 1: Unit Propagation
    while (unit_clause = find_unit_clause(formula)) != None:
        literal = get_single_literal(unit_clause)
        assignment[var(literal)] = value(literal)
        formula = propagate(formula, literal)
        if formula contains empty clause:
            return UNSAT
    
    // Step 2: Pure Literal Elimination
    for each pure_literal in find_pure_literals(formula):
        assignment[var(pure_literal)] = value(pure_literal)
        formula = eliminate(formula, pure_literal)
    
    // Step 3: Base Cases
    if formula is empty (no clauses):
        return SAT (assignment is satisfying)
    if formula contains empty clause:
        return UNSAT
    
    // Step 4: Choose Variable (Heuristic)
    variable = pick_unassigned_variable(formula)
    
    // Step 5: Branch
    if DPLL(formula ∪ {variable}, assignment ∪ {variable: TRUE}) == SAT:
        return SAT
    else:
        return DPLL(formula ∪ {¬variable}, assignment ∪ {variable: FALSE})
```

---

## Key Rules

### Rule 1: Unit Propagation (Boolean Constraint Propagation)
If a clause has exactly one unassigned literal, that literal **must be TRUE** to satisfy the clause. Assign it TRUE and simplify:
- Remove all clauses containing the literal (they are satisfied)
- Remove the negated literal from remaining clauses

```
Example:
Clauses: {A ∨ B}, {¬A}, {B ∨ C}
Unit clause: {¬A}  →  assign A = FALSE

After propagation:
- {A ∨ B}: Remove A (false) → {B}  (now also unit!)
- {¬A}: Satisfied (TRUE), remove clause
- {B ∨ C}: No change
- {B}: Unit clause! → assign B = TRUE
Final: {B ∨ C} satisfied → all clauses satisfied → SAT
Assignment: {A: FALSE, B: TRUE}
```

### Rule 2: Pure Literal Elimination
A literal is **pure** if its negation does not appear in any clause. Assign it TRUE to satisfy all its clauses.

```
Example:
Clauses: {A ∨ B}, {¬B ∨ C}, {A ∨ C}
Pure literals: A (¬A never appears), C (¬C never appears)
→ Assign A = TRUE: Removes {A ∨ B} and {A ∨ C}
→ Remaining: {¬B ∨ C}
→ C is pure in remaining, assign C = TRUE
→ All clauses satisfied → SAT
```

---

## Branching Heuristics

| Heuristic | Description | Strength |
|-----------|-------------|---------|
| **DLIS** (Dynamic Largest Individual Sum) | Choose literal appearing most in unsatisfied clauses | Classic |
| **MOMS** (Maximum Occurrences in clauses of Minimum Size) | Prefer variables in smallest clauses | Good for structured |
| **VSIDS** (Variable State Independent Decaying Sum) | Score based on conflict participation | Industry standard |
| **Random** | Random variable selection | Baseline |
| **JW** (Jeroslow-Wang) | Weight by clause size `2^(-|clause|)` | Balanced |

---

## Trace Example: Full DPLL Run

### Problem
```
Variables: {A, B, C}
CNF: (A ∨ B) ∧ (¬A ∨ C) ∧ (¬B ∨ ¬C) ∧ (A ∨ ¬C)
```

### Trace
```
Start: Assignment = {}

Step 1: No unit clauses, no pure literals

Branch: Try A = TRUE
  Propagate A = TRUE:
  - (A ∨ B): SATISFIED (remove)
  - (¬A ∨ C): Remove ¬A → (C) [UNIT!]
  - (¬B ∨ ¬C): No change
  - (A ∨ ¬C): SATISFIED (remove)

  Unit Propagation: C clause → C = TRUE
    - (C): SATISFIED (remove)
    - (¬B ∨ ¬C): Remove ¬C → (¬B) [UNIT!]

  Unit Propagation: ¬B → B = FALSE
    - (¬B): SATISFIED
    
  All clauses satisfied → SAT!
  Assignment: {A=TRUE, B=FALSE, C=TRUE}
```

---

## Complexity Analysis

| Metric | Value |
|--------|-------|
| Time Complexity | O(2^n) worst case |
| Space Complexity | O(n) for recursion stack |
| Practical Performance | Much better than 2^n due to pruning |
| NP-Completeness | SAT is NP-complete; DPLL is exact |

---

## SAT Result Interpretation

| Outcome | Meaning |
|---------|---------|
| `SAT` + assignment | Formula is satisfiable; assignment is a witness |
| `UNSAT` | Formula is unsatisfiable; no assignment exists |
| Empty clause reached | Current branch is UNSAT; backtrack |
| Empty formula | All clauses satisfied; current assignment works |

---

## DPLL vs. CDCL

| Feature | DPLL | CDCL |
|---------|------|------|
| Backtracking | Chronological | Non-chronological |
| Conflict Analysis | None | Learns new clauses |
| Restarts | No | Yes |
| Performance | Good for small problems | Scales to millions of variables |
| Standard | Classic | Modern industry standard |
