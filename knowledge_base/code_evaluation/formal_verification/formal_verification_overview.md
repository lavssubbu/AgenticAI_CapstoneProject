# Formal Verification Reference

## Overview
Formal verification is the process of mathematically proving or disproving the correctness of a system with respect to a formal specification. Unlike testing (which checks specific inputs), formal verification provides guarantees about ALL possible inputs and execution paths.

---

## Verification Approaches

### Approach 1: Model Checking
**Description**: Exhaustively explore all states of a finite-state system and check properties against them.

**Process**:
1. Build a formal model (state machine, Kripke structure)
2. Specify properties in temporal logic (LTL or CTL)
3. Model checker explores all reachable states
4. Reports SAT (property holds) or counterexample

**Tools**: SPIN, NuSMV, UPPAAL, TLA+, Alloy

**Strengths**: Fully automatic, produces counterexamples
**Weaknesses**: State explosion for large systems

---

### Approach 2: Theorem Proving (Deductive Verification)
**Description**: Use a proof assistant to construct a mathematical proof of correctness.

**Process**:
1. Specify program behavior using formal logic
2. Write proof scripts in the assistant's language
3. Proof assistant verifies each step

**Tools**: Coq, Isabelle/HOL, Lean 4, Agda, ACL2

**Strengths**: Handles unbounded/infinite state systems
**Weaknesses**: Requires significant human expertise and effort

---

### Approach 3: Abstract Interpretation
**Description**: Execute program symbolically on abstract domains to infer invariants without exploring all concrete states.

**Process**:
1. Choose an abstract domain (e.g., intervals, polyhedra, octagons)
2. Abstract program semantics into that domain
3. Compute fixpoint (invariant at each program point)
4. Check safety properties against invariants

**Tools**: Astrée, Polyspace, IKOS, Infer (Facebook)

**Strengths**: Fully automatic, scalable to large codebases
**Weaknesses**: May produce false positives (over-approximation)

---

### Approach 4: Symbolic Execution
**Description**: Execute program with symbolic inputs instead of concrete values; build path conditions.

**Process**:
1. Run program with symbolic variables instead of concrete inputs
2. At each branch, fork execution and add constraint to path condition
3. Use SMT solver to check satisfiability of each path
4. Find inputs that trigger bugs or prove property holds

**Tools**: KLEE, S2E, angr, Manticore

**Strengths**: Generates concrete test inputs for bugs
**Weaknesses**: Path explosion for large programs; loops are challenging

---

## Hoare Logic

### Definition
A formal system for reasoning about program correctness using **Hoare triples**:

```
{P} C {Q}
```
- **P** = Precondition (what must be true before executing C)
- **C** = Command/Program
- **Q** = Postcondition (what is guaranteed to be true after C executes)

### Partial vs Total Correctness
- **Partial correctness**: If P holds and C terminates, then Q holds
- **Total correctness**: If P holds, then C terminates AND Q holds

---

### Hoare Logic Rules

**Skip Rule**:
```
{P} skip {P}
```

**Assignment Rule** (backwards):
```
{P[E/x]} x := E {P}
```
(Replace x with E in Q to get the precondition P)

**Sequence Rule**:
```
{P} C1 {R}    {R} C2 {Q}
─────────────────────────
      {P} C1; C2 {Q}
```

**Conditional Rule**:
```
{P ∧ B} C1 {Q}    {P ∧ ¬B} C2 {Q}
────────────────────────────────────
    {P} if B then C1 else C2 {Q}
```

**While Rule** (Loop Invariant):
```
{I ∧ B} C {I}
─────────────────────────────────
{I} while B do C {I ∧ ¬B}
```
Where **I** is the loop invariant (holds before and after each iteration).

**Consequence Rule**:
```
P' → P    {P} C {Q}    Q → Q'
───────────────────────────────
         {P'} C {Q'}
```

---

### Loop Invariant Examples

```python
# Program: Sum of array
i = 0
total = 0
while i < n:
    total += arr[i]
    i += 1

# Loop Invariant: total == sum(arr[0..i-1]) AND 0 <= i <= n
# Precondition:  i == 0 AND total == 0
# Postcondition: total == sum(arr[0..n-1])
```

```python
# Program: Binary search
lo, hi = 0, n-1
result = -1
while lo <= hi:
    mid = (lo + hi) // 2
    if arr[mid] == target:
        result = mid
        break
    elif arr[mid] < target:
        lo = mid + 1
    else:
        hi = mid - 1

# Loop Invariant: target NOT in arr[0..lo-1] AND target NOT in arr[hi+1..n-1]
```

---

## Temporal Logic

### Linear Temporal Logic (LTL)
Expresses properties over sequences of states (paths).

| Operator | Symbol | Meaning |
|----------|--------|---------|
| Next | X φ | φ holds in the next state |
| Always/Globally | G φ | φ holds in all future states |
| Eventually/Finally | F φ | φ holds in some future state |
| Until | φ U ψ | φ holds until ψ becomes true |
| Weak Until | φ W ψ | φ holds until ψ, or φ holds forever |
| Release | φ R ψ | ψ holds until φ AND ψ hold together |

### CTL (Computation Tree Logic)
Quantifies over paths from a state:

| Operator | Symbol | Meaning |
|----------|--------|---------|
| For all paths | A | For every path from this state |
| There exists a path | E | For some path from this state |
| Combined: | AG φ | φ holds on all paths, always |
| Combined: | EF φ | φ holds on some path, eventually |
| Combined: | AF φ | φ holds on all paths, eventually |
| Combined: | EG φ | φ holds on some path, forever |

---

### Common Property Patterns

| Pattern | LTL | Meaning |
|---------|-----|---------|
| **Safety**: Nothing bad ever happens | `G ¬bad` | `bad` state is never reached |
| **Liveness**: Something good eventually happens | `G(request → F response)` | Every request eventually gets a response |
| **Absence**: Event never occurs | `G ¬event` | Event never happens |
| **Existence**: Event eventually occurs | `F event` | Event happens at some point |
| **Response**: P always leads to Q | `G(P → F Q)` | P triggers Q eventually |
| **Precedence**: P precedes Q | `¬Q U P` | Q doesn't happen before P |

---

## SMT Solvers in Verification

### What is an SMT Solver?
**Satisfiability Modulo Theories (SMT)** extends SAT solving with theories:
- Integer/real arithmetic
- Arrays and bit-vectors
- Strings and regular expressions
- Uninterpreted functions

**Tools**: Z3 (Microsoft), CVC5, Yices, Boolector

### Z3 Usage Example (Python API)
```python
from z3 import *

# Prove: if x > 0 and y > 0, then x + y > 0
x, y = Ints('x y')
solver = Solver()
solver.add(x > 0)
solver.add(y > 0)
solver.add(Not(x + y > 0))  # Negate the property
result = solver.check()
# If UNSAT → property is proven
# If SAT  → counterexample exists (solver.model())
```

---

## Verification Tools Catalog

| Tool | Type | Languages | Best For |
|------|------|-----------|---------|
| **Dafny** | Deductive (auto) | Dafny | General purpose; spec+code in one language |
| **Coq** | Theorem prover | Gallina | Certified algorithms, type theory |
| **Isabelle/HOL** | Theorem prover | Isar | Mathematical proofs, protocols |
| **Lean 4** | Theorem prover | Lean | Math formalization, growing ecosystem |
| **CBMC** | Model checker | C/C++ | Bounded model checking for C programs |
| **KLEE** | Symbolic execution | C/LLVM | Test case generation, bug finding |
| **Infer** | Abstract interpretation | Java/C/C++/ObjC | Production code at scale (Meta) |
| **SPIN** | Model checker | Promela | Concurrent protocol verification |
| **TLA+** | Model checker | TLA+ | Distributed systems design |
| **Astrée** | Abstract interpretation | C | Safety-critical embedded (aerospace) |

---

## Verification vs. Testing

| Aspect | Testing | Formal Verification |
|--------|---------|-------------------|
| Coverage | Finite test cases | All possible inputs |
| Guarantees | "Works for these cases" | Mathematical proof |
| Scalability | Scales well | Limited by complexity |
| Bug finding | Finds concrete bugs | Proves or disproves properties |
| Effort | Moderate | High (theorem proving) |
| Automation | Mostly automatic | Varies by approach |
