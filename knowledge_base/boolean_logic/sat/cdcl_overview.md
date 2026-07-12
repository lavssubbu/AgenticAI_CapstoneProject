# CDCL — Conflict-Driven Clause Learning

## Overview
**Conflict-Driven Clause Learning (CDCL)** is the algorithm powering modern industrial SAT solvers (MiniSAT, Glucose, Lingeling, CaDiCaL). It extends DPLL with non-chronological backtracking and clause learning.

---

## Key Innovations Over DPLL

| Feature | DPLL | CDCL |
|---------|------|------|
| Backtracking | Chronological (one level at a time) | Non-chronological (jump many levels) |
| Conflict analysis | None | Analyzes conflict, learns new clause |
| Clause learning | No | Yes — adds learned clauses to formula |
| Restarts | No | Yes — escape bad search regions |
| Variable heuristics | Simple | VSIDS (activity-based) |

---

## CDCL Algorithm

```
function CDCL(formula):
    assignment = {}
    decision_level = 0
    implication_graph = {}
    
    // Initial unit propagation
    status = unit_propagate(formula, assignment, 0)
    if status == CONFLICT:
        return UNSAT
    
    while not all_variables_assigned(formula, assignment):
        
        // 1. DECIDE: Pick unassigned variable and branch
        variable = pick_decision_variable()  // VSIDS heuristic
        decision_level += 1
        assign(variable, value, decision_level, assignment)
        
        // 2. PROPAGATE: Boolean Constraint Propagation (BCP)
        status = unit_propagate(formula, assignment, decision_level)
        
        while status == CONFLICT:
            
            // 3. ANALYZE: Learn from the conflict
            learned_clause, backjump_level = analyze_conflict(implication_graph)
            
            if backjump_level < 0:
                return UNSAT  // Conflict at level 0 — UNSAT
            
            // 4. LEARN: Add the learned clause to the formula
            formula.add_clause(learned_clause)
            
            // 5. BACKJUMP: Non-chronological backtracking
            decision_level = backjump_level
            undo_assignments_above(backjump_level, assignment)
            
            // 6. RESTART (occasionally): Reset to level 0
            if should_restart():
                decision_level = 0
                undo_all_decisions(assignment)
                // Learned clauses are kept!
            
            // Unit propagate with new clause
            status = unit_propagate(formula, assignment, decision_level)
    
    return SAT, assignment
```

---

## Conflict Analysis and Clause Learning

### Implication Graph
At each decision level, unit propagation creates an **implication graph**:
- Nodes: literals (variable assignments)
- Edges: reason clauses (literal X implies literal Y via clause C)

### Conflict Analysis
When a conflict occurs (empty clause), the solver:
1. Identifies the **conflict clause** (the empty clause)
2. Traces back through the implication graph
3. Finds the **cut** that separates the conflict from the decisions
4. Generates a **learned clause** — the negation of the asserting set of literals

### First UIP (Unique Implication Point)
The standard heuristic: find the First Unique Implication Point (First UIP) in the conflict graph — the most recent decision-level node that dominates the conflict.

The **learned clause** contains:
- The negation of the First UIP literal
- Negations of all decision/implied literals at other levels that caused the conflict

### Example
```
Decision: A=TRUE @ level 3
Implication: B=FALSE @ level 3 (via clause: A ∨ B)
Implication: C=TRUE @ level 3 (via clause: ¬B ∨ C)
Conflict: ¬C @ level 3 (via clause: ¬C ∨ D) where D=FALSE was set at level 1

First UIP: A (decision at level 3 that uniquely causes conflict)
Learned clause: (¬A ∨ ¬D)  [Negate UIP and other level decisions]
Backjump level: 1 (highest level other than 3 in the learned clause)
```

---

## Variable Activity Heuristic (VSIDS)

**Variable State Independent Decaying Sum (VSIDS)**:
1. Each variable has an **activity score**
2. Variables involved in conflict resolution get their score **bumped**
3. All scores periodically **decay** (multiplied by 0.95)
4. Solver always picks the **highest activity** unassigned variable

**Effect**: Focuses search on variables recently involved in conflicts — highly effective in practice.

```
// Activity update after conflict involving variables V:
for v in V:
    activity[v] += 1.0

// Periodic decay:
for v in all_variables:
    activity[v] *= 0.95
```

---

## Restart Strategies

Restarts allow the solver to escape bad search regions while keeping learned clauses.

| Strategy | Description |
|----------|-------------|
| **Fixed** | Restart every N conflicts |
| **Geometric** | Multiply restart interval by factor each time |
| **Luby** | Follows the Luby sequence: 1,1,2,1,1,2,4,1,1,2,4,8,... |
| **Glucose** | Based on LBD (Literal Block Distance) of learned clauses |

---

## Clause Quality Metrics

Not all learned clauses are equally useful. Low-quality clauses are periodically deleted.

| Metric | Description |
|--------|-------------|
| **LBD** (Literal Block Distance) | Number of distinct decision levels in clause; lower = better |
| **Size** | Smaller clauses are more useful |
| **Activity** | How recently the clause was used in a conflict |

Clauses with LBD = 1 (all literals from same level) are "glue clauses" — always kept.

---

## Performance Comparison: DPLL vs CDCL

| Problem | DPLL | CDCL | Speedup |
|---------|------|------|---------|
| 20-variable random 3-SAT | Seconds | Instant | 100x |
| Industrial VLSI circuit | Hours+ | Minutes | 100x+ |
| 100-variable structured SAT | Intractable | Seconds | ∞ |
| Cryptographic problems | Intractable | Hours | Practical |

---

## SAT Solver Implementations

| Solver | Algorithm | Features |
|--------|-----------|---------|
| **MiniSAT** | CDCL | Clean reference implementation |
| **Glucose** | CDCL | LBD-based clause management |
| **CaDiCaL** | CDCL | State-of-the-art, many heuristics |
| **Lingeling** | CDCL | Competition winner, preprocessing |
| **CryptoMiniSAT** | CDCL | XOR clauses, cryptography focus |
| **Z3** | CDCL + theories | SMT = SAT + background theories |
