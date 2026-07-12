# Karnaugh Map (K-Map) Layout and Minimization Rules

## Overview
A Karnaugh map is a visual method for simplifying boolean expressions. It provides a systematic way to identify and eliminate redundant terms by grouping adjacent cells that differ in exactly one variable.

---

## K-Map Layouts

### 2-Variable K-Map (4 cells)
```
        B=0   B=1
  A=0 |  0  |  1  |
  A=1 |  2  |  3  |
```
Cell numbers represent minterms: m₀, m₁, m₂, m₃

Variable ordering: A (rows), B (columns)

### 3-Variable K-Map (8 cells)
```
         BC=00  BC=01  BC=11  BC=10
   A=0  |  0  |  1  |  3  |  2  |
   A=1  |  4  |  5  |  7  |  6  |
```
**CRITICAL**: Column order uses **Gray code** (00, 01, 11, 10) — NOT binary order!

### 4-Variable K-Map (16 cells)
```
          CD=00  CD=01  CD=11  CD=10
  AB=00  |  0  |  1  |  3  |  2  |
  AB=01  |  4  |  5  |  7  |  6  |
  AB=11  | 12  | 13  | 15  | 14  |
  AB=10  |  8  |  9  | 11  | 10  |
```
Both rows and columns use Gray code ordering.

### 5-Variable K-Map (32 cells)
Use two 4-variable maps side by side (for variable E=0 and E=1).

---

## Gray Code Ordering (Critical Rule)

The Gray code ensures that **adjacent cells differ in exactly one variable**. This is essential for valid groupings.

| Index | Gray Code | Binary |
|-------|-----------|--------|
| 0 | 00 | 00 |
| 1 | 01 | 01 |
| 2 | 11 | 10 |
| 3 | 10 | 11 |

**Do NOT use binary ordering (00, 01, 10, 11) — this would break adjacency.**

---

## Grouping Rules

### Rule 1: Valid Group Sizes
Groups must contain exactly **1, 2, 4, 8, or 16 cells** (powers of 2 only).
- Groups of 3, 5, 6, 7, etc. are **invalid**

### Rule 2: Rectangular Groups Only
Groups must form a **rectangle** in the K-map (including wrap-around).

### Rule 3: Adjacency and Wrapping
Cells are adjacent if they differ in exactly one variable. The K-map **wraps around** on all edges:
- Left edge wraps to right edge
- Top edge wraps to bottom edge
- Corners can form groups together

```
3-Variable wrap example:
Column BC=00 is adjacent to BC=10 (differ only in C)

4-Variable corner group:
Cells 0, 2, 8, 10 form a valid 2×2 group (top-left + top-right + bottom-left + bottom-right wrapping)
```

### Rule 4: Cells Can Be Reused
The same cell (minterm) can appear in multiple groups. Choose groups to cover all 1-cells with the fewest, largest groups.

### Rule 5: Don't-Care Conditions
- Don't-care cells (marked X) can be **treated as 1 or 0** — choose whatever makes larger groups
- Don't-cares are never required to be covered; they are optional inclusions

---

## Identifying Prime Implicants

A **prime implicant** is a group of 1-cells that:
1. Cannot be enlarged further (adding one more cell breaks group validity)
2. Is a rectangle of a power-of-2 size

An **essential prime implicant** is a prime implicant that is the **only** group covering at least one 1-cell.

### Algorithm
1. Identify all prime implicants (all maximal valid groups of 1-cells)
2. Mark essential prime implicants (those that uniquely cover a cell)
3. Include all essential prime implicants in the solution
4. For remaining uncovered 1-cells, use Petrick's method or greedy selection

---

## Reading the Minimized Expression

After grouping, each group produces **one product term** (AND of literals):
- Variables that **do NOT change** across the group appear in the term
- Variables that **change** across the group are **eliminated**
- If a variable is always 0 in the group → it appears **negated** in the term
- If a variable is always 1 in the group → it appears **un-negated** in the term

The final SOP (Sum of Products) = OR of all group terms.

---

## Worked K-Map Examples

### Example 1: 2-Variable
```
Function: f(A,B) = m(1,2,3)
         B=0  B=1
   A=0 |  0  |  1  |
   A=1 |  1  |  1  |

Groups:
- {m1, m3} (column B=1): B is always 1, A changes → term: B
- {m2, m3} (row A=1): A is always 1, B changes → term: A

Result: f = A ∨ B
```

### Example 2: 3-Variable
```
Function: f(A,B,C) = m(0,1,4,5)
          BC=00  BC=01  BC=11  BC=10
   A=0  |  1  |  1  |  0  |  0  |
   A=1  |  1  |  1  |  0  |  0  |

Group: {m0,m1,m4,m5} — A changes, B always 0, C changes
→ B is always 0 → term: ¬B

Result: f = ¬B
```

### Example 3: 4-Variable with Don't-Cares
```
Function: f(A,B,C,D) = m(1,3,5,7,9) + d(11,12,13,14,15)
(d = don't care)

Use don't-cares to form larger groups:
Group 1: {1,3,5,7,9,11,13,15} — all cells with D=1 (D always 1, others change) → term: D
(using don't-cares 11,13,15)

Result: f = D
```

---

## SOP vs POS from K-Map

| Form | Group | K-Map Cells Used |
|------|-------|-----------------|
| **SOP** (Sum of Products) | Group 1-cells | Standard approach |
| **POS** (Product of Sums) | Group 0-cells | Negate the result |

For POS:
1. Group all 0-cells in the K-map
2. Read each group as a **sum term** (OR of literals, negating the grouping logic)
3. AND all sum terms together

---

## Common K-Map Mistakes

| Mistake | Correct Approach |
|---------|-----------------|
| Using binary column order | Use Gray code: 00, 01, 11, 10 |
| Groups of size 3 | Only powers of 2: 1,2,4,8,16 |
| Non-rectangular groups | Groups must be rectangles (with wrap) |
| Forgetting wrap-around | Top/bottom and left/right edges connect |
| Including don't-cares as required | Don't-cares are optional — include only if they help |
| Not choosing largest groups | Always prefer the largest valid group |
