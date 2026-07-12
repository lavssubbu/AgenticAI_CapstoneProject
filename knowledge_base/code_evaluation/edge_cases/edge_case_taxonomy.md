# Edge Case Testing Reference

## Overview
Edge cases are inputs that occur at the boundary of equivalence partitions or represent special/extreme conditions. Testing edge cases is critical because most bugs occur at boundaries, not in the middle of valid input ranges.

---

## Edge Case Taxonomy

### Category 1: Numeric Edge Cases

| Case | Example | Why It Matters |
|------|---------|---------------|
| Zero | `n = 0` | Division by zero, empty result |
| One | `n = 1` | Off-by-one, single iteration |
| Negative | `n = -5` | Sign errors, unsigned overflow |
| Maximum value | `INT_MAX = 2^31 - 1` | Integer overflow on increment |
| Minimum value | `INT_MIN = -2^31` | Overflow on negation (`-INT_MIN` overflows) |
| Floating point min | `1e-308` | Underflow |
| Floating point max | `1e+308` | Overflow to Infinity |
| NaN | `float('nan')` | Any comparison returns False |
| Infinity | `float('inf')` | Arithmetic with infinity |
| Negative zero | `-0.0` | May behave differently in comparisons |

### Category 2: String Edge Cases

| Case | Example | Why It Matters |
|------|---------|---------------|
| Empty string | `""` | Length 0, no iteration |
| Single character | `"a"` | Off-by-one in substring operations |
| All spaces | `"   "` | Whitespace handling |
| Newlines | `"line1\nline2"` | Line count, splitting |
| Unicode characters | `"héllo"`, `"日本語"` | Encoding issues, length miscounts |
| Very long string | `"a" * 10^6` | Memory, timeout |
| Special chars | `"<script>alert(1)</script>"` | Injection vulnerabilities |
| Null bytes | `"hello\x00world"` | String termination in C |
| Leading/trailing spaces | `" hello "` | Trim operations |

### Category 3: Collection / Array Edge Cases

| Case | Example | Why It Matters |
|------|---------|---------------|
| Empty collection | `[]`, `{}`, `""` | Iteration, first/last access |
| Single element | `[1]` | Min/max, sort stability |
| All same elements | `[5, 5, 5, 5]` | Duplicates handling |
| Sorted ascending | `[1, 2, 3, 4]` | Best case for some sorts |
| Sorted descending | `[4, 3, 2, 1]` | Worst case for some sorts |
| Already sorted (stability) | Stable sort must preserve equal element order |  |
| Very large collection | `list(range(10^7))` | Memory, performance |
| Nested collections | `[[1, 2], [3, [4, 5]]]` | Recursion, depth |
| Collection with None | `[1, None, 3]` | Comparison errors |

### Category 4: Tree / Graph Edge Cases

| Case | Example | Why It Matters |
|------|---------|---------------|
| Empty tree | `root = None` | Base case handling |
| Single node | Only root, no children | Leaf case |
| Perfectly balanced | BST balanced | Best-case traversal |
| Completely skewed | Linear chain (worst BST) | O(n) instead of O(log n) |
| Graph with no edges | Disconnected isolated nodes | Connectivity algorithms |
| Cyclic graph | A → B → A | DFS/BFS infinite loop without visited set |
| Self-loop | Node pointing to itself | Cycle detection |
| Disconnected graph | Multiple components | BFS/DFS must visit all components |

### Category 5: Date/Time Edge Cases

| Case | Why It Matters |
|------|---------------|
| Leap year (Feb 29) | Date arithmetic errors |
| Year 2000 | Historical Y2K |
| DST transitions | "Spring forward / Fall back" time gaps |
| Midnight | 00:00:00 boundary |
| End of month | 31st doesn't exist in all months |
| Different timezones | UTC offset handling |
| Epoch (1970-01-01) | Unix timestamp = 0 |

### Category 6: Concurrency Edge Cases

| Case | Why It Matters |
|------|---------------|
| Zero threads | No parallelism |
| Single thread | Same as sequential |
| Many threads (stress) | Race conditions, deadlock |
| Thread exits immediately | Cleanup handling |
| Shared resource contention | Lock ordering, starvation |

---

## Equivalence Partitioning

Group inputs into equivalence classes where behavior is expected to be the same. Test one value from each class plus boundaries.

### Example: Function `is_valid_age(age: int) -> bool` (valid: 0-120)

| Class | Range | Representative | Expected |
|-------|-------|---------------|---------|
| Too small | age < 0 | -1 | False |
| Boundary low | age = 0 | 0 | True |
| Valid | 0 < age < 120 | 50 | True |
| Boundary high | age = 120 | 120 | True |
| Too large | age > 120 | 121 | False |

---

## Boundary Value Analysis (BVA)

For each range [min, max], test: `min-1`, `min`, `min+1`, `max-1`, `max`, `max+1`

```python
# For is_valid_age(0, 120):
test_cases = [-1, 0, 1, 119, 120, 121]

# For array index [0, len-1]:
test_cases = [-1, 0, 1, len-2, len-1, len]
```

---

## Edge Case Test Templates by Data Type

### Integer Function Edge Cases
```python
edge_cases_int = [0, 1, -1, 2, -2, 
                  2**31 - 1, -2**31,  # int32 bounds
                  2**63 - 1, -2**63]  # int64 bounds
```

### String Function Edge Cases
```python
edge_cases_str = ["", "a", " ", "  ", "\n", "\t",
                  "a" * 10000,  # very long
                  "héllo",      # unicode
                  "hello\x00",  # null byte
                  "<script>",   # injection attempt
                  "\\", "\"", "'"]
```

### List Function Edge Cases
```python
edge_cases_list = [[], [1], [1, 1], [1, 2], 
                   list(range(10000)),  # large
                   [None, None],
                   [[1, 2], [3, 4]],   # nested
                   list(range(100, 0, -1))]  # reversed
```

### Float Function Edge Cases
```python
import math, sys
edge_cases_float = [0.0, -0.0, 1.0, -1.0,
                    sys.float_info.max,
                    sys.float_info.min,
                    float('inf'), float('-inf'),
                    float('nan'),
                    0.1 + 0.2,  # precision issue
                    1e-300, 1e300]
```

---

## Property-Based Testing

Instead of writing specific test cases, define properties that must always hold:

```python
# Using hypothesis library (Python)
from hypothesis import given, strategies as st

@given(st.lists(st.integers()))
def test_sort_is_sorted(lst):
    result = my_sort(lst)
    assert result == sorted(lst)   # Property: output equals sorted input

@given(st.integers(), st.integers())
def test_add_commutative(a, b):
    assert add(a, b) == add(b, a)  # Property: commutativity
```

### Common Properties to Test
| Property | Example |
|----------|---------|
| Idempotence | `sort(sort(x)) == sort(x)` |
| Commutativity | `add(a,b) == add(b,a)` |
| Inverse operations | `decode(encode(x)) == x` |
| Invariant preservation | Length unchanged after sort |
| Monotonicity | Larger input → larger output |
| Boundedness | Output always within expected range |
