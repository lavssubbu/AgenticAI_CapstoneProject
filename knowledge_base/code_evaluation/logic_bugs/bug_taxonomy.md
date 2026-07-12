# Logic Bug Taxonomy Reference

## Overview
Logic bugs are programming errors where the code runs without crashing but produces incorrect results due to flawed logic. Unlike syntax errors, logic bugs pass compilation but violate the program's intended behavior.

---

## Category 1: Off-By-One Errors

### Description
Incorrect boundary values in loops, array accesses, or range checks.

### Subtypes
- **Fence-post error**: Using `<` vs `<=` incorrectly
- **Zero-index confusion**: Treating 1-indexed data as 0-indexed or vice versa
- **Loop iteration count**: Iterating n times vs n-1 times

### Examples
```python
# BUG: Should be range(n), not range(n-1)
def sum_array(arr):
    total = 0
    for i in range(len(arr) - 1):  # Misses last element!
        total += arr[i]
    return total

# BUG: Off-by-one in boundary check
def is_valid_index(arr, i):
    return 0 <= i < len(arr)  # CORRECT
    return 0 <= i <= len(arr) # BUG: allows i == len(arr) (out of bounds)
```

### Detection Patterns
- Loop bounds using `len(arr) - 1` when full length expected
- `<=` where `<` is correct (or vice versa) in comparisons
- Binary search midpoint errors

---

## Category 2: Incorrect Conditional Logic

### Description
Wrong boolean conditions causing incorrect branching.

### Subtypes
- **Wrong comparison operator**: `>` vs `>=`, `==` vs `is`
- **Inverted condition**: Negating the wrong side
- **Missing `else` branch**: Only handling one case
- **Wrong logical connector**: Using `and` where `or` is needed

### Examples
```python
# BUG: Using 'is' instead of '==' for value comparison
if x is 5:  # BUG: 'is' checks identity, not value
    pass

# BUG: Wrong logical connector
def can_proceed(authenticated, authorized):
    return authenticated and authorized  # Correct
    return authenticated or authorized   # BUG: too permissive

# BUG: Condition checks wrong variable
if user.age > 18:    # Correct
if user.id > 18:     # BUG: checks id instead of age
```

### Detection Patterns
- `is` / `is not` used for non-None value comparisons
- Logical operators `and`/`or` that seem inconsistent with the function name
- Conditions that appear inverted relative to their variable names

---

## Category 3: Wrong Loop Termination

### Description
Loops that terminate too early, too late, or never.

### Subtypes
- **Infinite loop**: Condition never becomes false
- **Premature exit**: `break` or condition exits loop before completion
- **Wrong loop variable update**: Loop variable not updated correctly

### Examples
```python
# BUG: Infinite loop — i never changes
i = 0
while i < 10:
    print(i)
    # Missing: i += 1

# BUG: Loop modifies list while iterating over it
items = [1, 2, 3, 4]
for item in items:
    if item % 2 == 0:
        items.remove(item)  # BUG: skips elements

# BUG: Loop exits before processing all elements
for i, val in enumerate(data):
    if val == sentinel:
        break        # BUG: might break before processing target
    process(val)
```

---

## Category 4: Null / None Dereference

### Description
Accessing attributes or calling methods on null/None values.

### Examples
```python
# BUG: find() returns None when not found
def get_user_name(user_id):
    user = db.find(user_id)
    return user.name  # BUG: if user is None, NullPointerException

# CORRECT:
def get_user_name(user_id):
    user = db.find(user_id)
    if user is None:
        return "Unknown"
    return user.name
```

---

## Category 5: Integer Overflow / Underflow

### Description
Arithmetic produces values outside the representable range.

### Examples
```java
// BUG in Java: int overflow
int a = Integer.MAX_VALUE;
int b = a + 1;  // Wraps to Integer.MIN_VALUE (negative!)

// BUG: Binary search midpoint overflow
int mid = (lo + hi) / 2;    // BUG if lo + hi overflows
int mid = lo + (hi - lo) / 2; // CORRECT
```

---

## Category 6: Floating Point Precision Errors

### Description
Floating-point arithmetic introduces rounding errors.

### Examples
```python
# BUG: Exact equality with floats
0.1 + 0.2 == 0.3  # False! (0.30000000000000004)

# CORRECT:
import math
math.isclose(0.1 + 0.2, 0.3)  # True

# BUG: Currency calculation with floats
price = 1.10 * 3  # 3.3000000000000003

# CORRECT: Use Decimal for money
from decimal import Decimal
price = Decimal('1.10') * 3  # 3.30
```

---

## Category 7: Race Conditions (Concurrency)

### Description
Outcome depends on the timing/ordering of concurrent operations.

### Examples
```python
# BUG: Race condition on shared counter
counter = 0
def increment():
    global counter
    counter += 1  # Read-modify-write is NOT atomic

# CORRECT: Use locks
import threading
lock = threading.Lock()
def increment():
    global counter
    with lock:
        counter += 1
```

---

## Category 8: Wrong Variable Scope / Shadowing

### Description
Using or modifying the wrong variable due to scope issues.

### Examples
```python
# BUG: Shadowing outer variable
x = 10
def compute():
    x = 20  # Creates local x, does NOT modify outer x
    return x

# BUG: Closure variable capture (Python)
funcs = []
for i in range(3):
    funcs.append(lambda: i)  # All lambdas capture same 'i'
# All return 2 (final value of i)

# CORRECT:
funcs.append(lambda i=i: i)  # Capture current value
```

---

## Category 9: Wrong Algorithm / Data Structure

### Description
Using the wrong algorithm leads to incorrect results even if implementation is bug-free.

### Examples
- Using greedy when dynamic programming is needed
- Using BFS when DFS order is required
- Using a set when order matters (use list)
- Binary search on unsorted array
- Using mutable default arguments in Python

---

## Category 10: Operator Precedence Mistakes

### Description
Misunderstanding operator precedence produces incorrect calculations.

### Examples
```python
# BUG: Precedence confusion
result = 2 + 3 * 4   # = 14, not 20

# BUG: Bitwise vs logical
if x & 1 == 0:   # BUG: == has higher precedence than &
                  # Parsed as: x & (1 == 0) = x & False = 0
if (x & 1) == 0: # CORRECT

# BUG: Exponentiation associativity
2 ** 3 ** 2  # = 2**(3**2) = 2**9 = 512, not (2**3)**2 = 64
```

---

## Detection Heuristics Summary

| Bug Type | Detection Signal |
|----------|-----------------|
| Off-by-one | `len-1`, `<=` vs `<`, fence conditions |
| Wrong condition | `is` for values, logical connectors mismatch |
| Infinite loop | Loop variable not modified in body |
| Null deref | No null-check before member access |
| Integer overflow | MAX_VALUE ± constant, midpoint `(lo+hi)/2` |
| Float precision | Exact `==` with float arithmetic |
| Race condition | Shared mutable state without locks |
| Scope shadowing | Same name inside and outside function |
| Precedence | Bitwise operators mixed with comparison |
