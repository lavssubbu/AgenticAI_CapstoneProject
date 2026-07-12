# Big-O Complexity Reference Guide

## Overview
Time complexity describes how the runtime of an algorithm scales with input size n. Space complexity describes how memory usage scales. Both use Big-O notation to express worst-case growth.

---

## Complexity Classes

### O(1) — Constant Time
- **Description**: Runtime does not depend on input size
- **Examples**: Array index access, hash table lookup, stack push/pop
- **Code Pattern**:
```python
def get_first(arr):
    return arr[0]  # O(1)

def is_even(n):
    return n % 2 == 0  # O(1)
```

### O(log n) — Logarithmic Time
- **Description**: Input is repeatedly halved; very efficient
- **Examples**: Binary search, balanced BST operations, heap operations
- **Code Pattern**:
```python
def binary_search(arr, target):
    lo, hi = 0, len(arr) - 1
    while lo <= hi:          # O(log n): halves search space each iteration
        mid = lo + (hi - lo) // 2
        if arr[mid] == target: return mid
        elif arr[mid] < target: lo = mid + 1
        else: hi = mid - 1
    return -1
```

### O(n) — Linear Time
- **Description**: Single pass through input
- **Examples**: Linear search, sum of array, finding max/min
- **Code Pattern**:
```python
def find_max(arr):
    max_val = arr[0]
    for x in arr:      # O(n): visits each element once
        if x > max_val:
            max_val = x
    return max_val
```

### O(n log n) — Linearithmic Time
- **Description**: Common in efficient sorting and divide-and-conquer
- **Examples**: Merge sort, heap sort, quicksort (average), FFT
- **Code Pattern**:
```python
# Merge sort: divides n times (log n levels), merges n elements per level
def merge_sort(arr):
    if len(arr) <= 1:
        return arr
    mid = len(arr) // 2
    left = merge_sort(arr[:mid])   # T(n/2)
    right = merge_sort(arr[mid:])  # T(n/2)
    return merge(left, right)      # O(n)
# T(n) = 2T(n/2) + O(n) → O(n log n) by Master Theorem
```

### O(n²) — Quadratic Time
- **Description**: Nested iterations over the input
- **Examples**: Bubble sort, insertion sort, selection sort, checking all pairs
- **Code Pattern**:
```python
def bubble_sort(arr):
    n = len(arr)
    for i in range(n):         # Outer loop: O(n)
        for j in range(n-i-1): # Inner loop: O(n)
            if arr[j] > arr[j+1]:
                arr[j], arr[j+1] = arr[j+1], arr[j]
# Total: O(n × n) = O(n²)
```

### O(n³) — Cubic Time
- **Description**: Three nested loops
- **Examples**: Naive matrix multiplication, Floyd-Warshall
- **Code Pattern**:
```python
def matrix_multiply(A, B, n):
    C = [[0]*n for _ in range(n)]
    for i in range(n):       # O(n)
        for j in range(n):   # O(n)
            for k in range(n): # O(n)
                C[i][j] += A[i][k] * B[k][j]
    return C
# Total: O(n³)
```

### O(2^n) — Exponential Time
- **Description**: Each new input doubles the work; grows extremely fast
- **Examples**: Naive Fibonacci (recursive), power set generation, naive TSP
- **Code Pattern**:
```python
def fib_naive(n):
    if n <= 1: return n
    return fib_naive(n-1) + fib_naive(n-2)  # O(2^n) — each call branches twice
```

### O(n!) — Factorial Time
- **Description**: Generates all permutations; only feasible for n ≤ 12
- **Examples**: Brute-force TSP, generating all permutations
- **Code Pattern**:
```python
from itertools import permutations
def all_perms(arr):
    return list(permutations(arr))  # O(n!)
```

---

## Complexity Comparison Table

| n | O(1) | O(log n) | O(n) | O(n log n) | O(n²) | O(2^n) | O(n!) |
|---|------|----------|------|------------|-------|--------|-------|
| 1 | 1 | 1 | 1 | 1 | 1 | 2 | 1 |
| 10 | 1 | 3 | 10 | 33 | 100 | 1,024 | 3.6M |
| 100 | 1 | 7 | 100 | 664 | 10,000 | 10^30 | 10^157 |
| 1,000 | 1 | 10 | 1K | 10K | 1M | 10^301 | ∞ |
| 1,000,000 | 1 | 20 | 1M | 20M | 10^12 | ∞ | ∞ |

---

## Space Complexity Reference

| Algorithm | Time | Space |
|-----------|------|-------|
| Iterative algorithm | Varies | O(1) |
| Recursive DFS (unbalanced) | O(n) | O(n) stack |
| Recursive DFS (balanced tree) | O(n) | O(log n) stack |
| Merge sort | O(n log n) | O(n) |
| In-place quicksort | O(n log n) avg | O(log n) |
| Dynamic programming table | Varies | O(n) or O(n²) |
| Memoized recursion | Varies | O(n) memo table |
| BFS | O(V+E) | O(V) queue |
| Hash table | O(1) avg | O(n) |

---

## Complexity Detection Patterns

| Code Pattern | Complexity |
|-------------|-----------|
| Single loop `for i in range(n)` | O(n) |
| Two nested loops over n | O(n²) |
| Three nested loops over n | O(n³) |
| Halving: `while n > 1: n //= 2` | O(log n) |
| Recursive halving: T(n/2)+O(1) | O(log n) |
| Recursive halving: T(n/2)+O(n) | O(n log n) |
| Two recursive calls: T(n-1) + T(n-1) | O(2^n) |
| Loop inside recursion | Multiply: O(n × recursion depth) |
| Hash table lookup | O(1) average, O(n) worst |
| Sorting step | O(n log n) |

---

## Amortized Analysis

Some operations are occasionally expensive but cheap on average:

| Data Structure | Operation | Amortized | Worst Case |
|---------------|-----------|-----------|------------|
| Dynamic Array | append | O(1) | O(n) |
| Union-Find (path compression) | find | O(α(n)) ≈ O(1) | O(log n) |
| Fibonacci Heap | decrease-key | O(1) | O(log n) |
| Splay Tree | access | O(log n) | O(n) |

---

## Big-O vs Big-Θ vs Big-Ω

| Notation | Meaning | English |
|----------|---------|---------|
| O(f(n)) | Upper bound | "At most this fast" |
| Ω(f(n)) | Lower bound | "At least this slow" |
| Θ(f(n)) | Tight bound | "Exactly this fast" |

**Example**: Binary search is O(log n), Ω(1), Θ(log n)
