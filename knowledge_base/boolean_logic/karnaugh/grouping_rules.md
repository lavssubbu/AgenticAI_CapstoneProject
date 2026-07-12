# Karnaugh Map Grouping Rules and Prime Implicant Selection

## Complete Grouping Rules Reference

### Rule 1: Cell Values
- Only group cells containing **1** (or don't-care X for SOP minimization)
- Every 1-cell **must** be covered by at least one group

### Rule 2: Group Sizes
Valid group sizes are **only powers of 2**:
- Size 1 (2⁰): A single cell (minterm)
- Size 2 (2¹): Two adjacent cells (eliminates 1 variable)
- Size 4 (2²): Four adjacent cells (eliminates 2 variables)
- Size 8 (2³): Eight adjacent cells (eliminates 3 variables)
- Size 16 (2⁴): All 16 cells in a 4-variable map (expression = 1)

**Sizes 3, 5, 6, 7, 9, etc. are INVALID.**

### Rule 3: Rectangle Requirement
Groups must form a **rectangle** in the K-map when considering wrap-around.

Valid rectangle shapes (as grid coordinates):
- 1×1, 1×2, 1×4, 1×8 (horizontal strips)
- 2×1, 2×2, 2×4, 2×8 (2-row rectangles)
- 4×1, 4×2, 4×4 (4-row rectangles)
- etc.

### Rule 4: Wrap-Around Adjacency
The K-map wraps on **all four edges**:
- Left column wraps to right column
- Top row wraps to bottom row
- All four corners form a 2×2 group

#### Adjacency in 3-Variable K-Map
```
         BC=00  BC=01  BC=11  BC=10
   A=0  |  m0 |  m1 |  m3 |  m2 |
   A=1  |  m4 |  m5 |  m7 |  m6 |

Adjacent pairs (differ by 1 variable):
Horizontal: m0↔m1, m1↔m3, m3↔m2, m2↔m0 (wrap!)
Horizontal: m4↔m5, m5↔m7, m7↔m6, m6↔m4 (wrap!)
Vertical:   m0↔m4, m1↔m5, m3↔m7, m2↔m6
```

#### Adjacency in 4-Variable K-Map
```
          CD=00  CD=01  CD=11  CD=10
  AB=00  |  m0 |  m1 |  m3 |  m2 |
  AB=01  |  m4 |  m5 |  m7 |  m6 |
  AB=11  | m12 | m13 | m15 | m14 |
  AB=10  |  m8 |  m9 | m11 | m10 |

Row wrapping: AB=00 ↔ AB=10 (top ↔ bottom)
Column wrapping: CD=00 ↔ CD=10 (left ↔ right)
Corner group: {m0, m2, m8, m10} (2×2 corner group, all corners)
```

### Rule 5: Largest Groups Preferred
Always form the **largest possible** valid group. Larger groups produce simpler terms (fewer literals).

### Rule 6: Overlapping Groups Allowed
A cell can belong to **multiple groups**. Overlapping is fine and often necessary.

### Rule 7: Don't-Care Cells (X)
- May be treated as **0 or 1** — whatever creates larger valid groups
- Don't-cares never need to be covered — they are optional
- Include don't-cares in groups only if they enable a larger group

---

## Prime Implicant Algorithm

### Step 1: Find All Prime Implicants
A **prime implicant** is a group that:
1. Contains only 1-cells (and optionally X-cells)
2. Is a valid power-of-2 size rectangle
3. **Cannot be enlarged** while remaining valid

To find all prime implicants:
1. Start with all individual 1-cells
2. Try to merge adjacent pairs → valid? → merge
3. Try to merge 4-cell rectangles → valid? → merge
4. Continue until no more merging possible
5. All maximal groups are prime implicants

### Step 2: Build Coverage Matrix

Create a matrix:
- Rows: prime implicants
- Columns: 1-cells (not X-cells)
- Mark: which cells each prime implicant covers

```
           m1  m3  m5  m7
PI1 (m1,m3): X   X   -   -
PI2 (m5,m7): -   -   X   X
PI3 (m1,m5): X   -   X   -
PI4 (m3,m7): -   X   -   X
```

### Step 3: Identify Essential Prime Implicants
A prime implicant is **essential** if it is the **only PI** covering some 1-cell.

In the example above:
- If all cells are covered by 2 PIs each: none are essential → use Petrick's method
- If m1 is only covered by PI1: PI1 is essential

### Step 4: Petrick's Method (When No Essential PIs)
1. For each 1-cell, list all PIs that cover it: `P_cell = {PI_a, PI_b, ...}`
2. AND all these sets: `P = P_m1 ∧ P_m3 ∧ P_m5 ∧ P_m7`
3. Expand (multiply out): produces all valid cover combinations
4. Choose the term with **fewest PIs** (minimal cover)

---

## Reading the Simplified Expression

For each group in the final cover:
1. Identify which variables are **constant** across the group
2. Identify which variables **change** (these are eliminated)
3. Constant at 0 → variable appears **negated**
4. Constant at 1 → variable appears **un-negated**

### Reading Example (3-Variable)
```
Group {m4, m5, m6, m7}: A=1, B changes (0→1), C changes (0→1)
→ Only A is constant (at 1)
→ Term: A

Group {m0, m1, m4, m5}: A changes, B=0, C changes
→ Only B is constant (at 0)
→ Term: ¬B

Group {m1, m3, m5, m7}: A changes, B changes, C=1
→ Only C is constant (at 1)
→ Term: C
```

---

## Karnaugh Map Minimization Worked Example

### Problem: f(A,B,C,D) = m(0,1,2,3,8,9,10,11)

```
          CD=00  CD=01  CD=11  CD=10
  AB=00  |  1  |  1  |  1  |  1  |   ← all 1s
  AB=01  |  0  |  0  |  0  |  0  |   ← all 0s
  AB=11  |  0  |  0  |  0  |  0  |   ← all 0s
  AB=10  |  1  |  1  |  1  |  1  |   ← all 1s (wrap from AB=00)
```

**Group 1**: {m0,m1,m2,m3,m8,m9,m10,m11} — 8-cell group
- A: changes (0 and 1 present) → eliminate
- B: constant at 0 → ¬B
- C: changes → eliminate
- D: changes → eliminate
- Term: **¬B**

**Result**: f = ¬B (entire function simplifies to just "B is false"!)

---

## SOP vs POS Minimization

### SOP (Sum of Products) from K-Map
- Group all **1-cells**
- Read terms as product terms (ANDs)
- OR all terms together

### POS (Product of Sums) from K-Map
- Group all **0-cells**
- For each group, form a **sum term** (OR of literals)
- Variable constant at 0 → appears **un-negated** in sum term
- Variable constant at 1 → appears **negated** in sum term
- AND all sum terms together

### When to Use POS
- Use POS when there are fewer 0-cells than 1-cells
- POS produces fewer/smaller clauses in those cases
