# Code Smell Reference — Style and Quality Analysis

## Overview
Code smells are surface indicators of deeper problems in the code. They don't prevent code from running, but they make it harder to maintain, understand, and extend.

---

## Bloaters (Code that has grown too large)

### Long Method
- **Threshold**: > 20-30 lines in a single function
- **Problem**: Hard to understand, test, and reuse
- **Fix**: Extract sub-functions with meaningful names

```python
# BAD: 50-line function doing everything
def process_order(order):
    # validate inputs
    # calculate totals
    # apply discounts
    # process payment
    # send email
    # update inventory
    ...

# GOOD: Decomposed into focused functions
def process_order(order):
    validate_order(order)
    total = calculate_total(order)
    apply_discounts(order, total)
    process_payment(order)
    notify_customer(order)
    update_inventory(order)
```

### Large Class (God Object)
- **Threshold**: > 300-500 lines or > 15 methods
- **Problem**: Violates Single Responsibility Principle
- **Fix**: Extract classes, delegate responsibilities

### Long Parameter List
- **Threshold**: > 3-4 parameters
- **Problem**: Hard to remember order, easy to pass wrong values
- **Fix**: Group related parameters into objects or data classes

```python
# BAD:
def create_user(first_name, last_name, email, age, country, zip_code, phone):
    pass

# GOOD:
@dataclass
class UserInfo:
    first_name: str
    last_name: str
    email: str
    age: int
    country: str
    zip_code: str
    phone: str

def create_user(user_info: UserInfo):
    pass
```

---

## Object-Orientation Abusers

### Switch Statements on Type
- **Problem**: Adding a new type requires modifying all switch statements
- **Fix**: Use polymorphism / strategy pattern

```python
# BAD:
def process(shape):
    if shape.type == "circle":
        return math.pi * shape.radius ** 2
    elif shape.type == "rectangle":
        return shape.width * shape.height
    elif shape.type == "triangle":
        return 0.5 * shape.base * shape.height

# GOOD:
class Shape:
    def area(self): raise NotImplementedError

class Circle(Shape):
    def area(self): return math.pi * self.radius ** 2
```

### Refused Bequest
- Subclass inherits but doesn't use most of parent's methods
- **Fix**: Replace inheritance with composition

---

## Change Preventers

### Divergent Change
- One class is changed for many different reasons
- **Fix**: Split class by responsibility

### Shotgun Surgery
- One change requires modifying many different classes
- **Fix**: Move related code into one class

---

## Dispensables (Unnecessary Code)

### Duplicate Code (DRY Violation)
- **Detection**: Same code block appears in 2+ places
- **Problem**: Bug fixes must be applied in multiple places
- **Fix**: Extract method / function

```python
# BAD: Duplicated validation logic
def register_user(email, password):
    if not re.match(r'[^@]+@[^@]+\.[^@]+', email):
        raise ValueError("Invalid email")
    ...

def update_email(user, email):
    if not re.match(r'[^@]+@[^@]+\.[^@]+', email):
        raise ValueError("Invalid email")
    ...

# GOOD:
def validate_email(email):
    if not re.match(r'[^@]+@[^@]+\.[^@]+', email):
        raise ValueError("Invalid email")
```

### Dead Code
- Code that is never executed or reachable
- **Detection**: Functions never called, variables written but never read
- **Fix**: Remove it

### Speculative Generality
- Abstract classes/interfaces created for "future use" that never comes
- **Fix**: YAGNI (You Ain't Gonna Need It) — remove unused abstractions

### Comments as Excuses
- Code so complex it needs excessive comments to explain
- **Fix**: Refactor code to be self-explanatory

```python
# BAD:
# This function handles the case where the user is
# authenticated but only when the feature flag is enabled
# and it's not a weekend and the user has premium tier
def f(u, ff, t):
    ...

# GOOD:
def can_access_premium_feature(user, feature_flag, current_time):
    return (user.is_authenticated and
            feature_flag.is_enabled and
            not is_weekend(current_time) and
            user.tier == "premium")
```

---

## Couplers (Excessive Coupling)

### Feature Envy
- A method uses data from another class more than its own
- **Fix**: Move method to the class whose data it uses

### Inappropriate Intimacy
- Two classes are too tightly coupled, accessing each other's private data
- **Fix**: Use proper encapsulation

### Message Chains (Law of Demeter Violation)
```python
# BAD: Chain of .get() calls
department = company.get_department("engineering")
team = department.get_team("backend")
lead = team.get_lead()
salary = lead.get_salary()

# BETTER: Each class provides what others need
salary = company.get_engineering_lead_salary()
```

---

## Naming Smells

| Pattern | Problem | Fix |
|---------|---------|-----|
| Single letters `x, y, i` (outside loops) | Uninformative | Use descriptive names |
| Hungarian notation `strName, intAge` | Redundant with typing | Just `name`, `age` |
| Abbreviations `usr, mgr, calc` | Unclear to others | Spell out: `user`, `manager` |
| Boolean without is/has `active, enabled` | Unclear intent | `is_active`, `has_permission` |
| Generic names `data, result, temp, obj` | Tell nothing | Be specific |

---

## Metrics and Thresholds

| Metric | Good | Warning | Bad |
|--------|------|---------|-----|
| Lines per function | ≤ 20 | 20-50 | > 50 |
| Lines per class | ≤ 200 | 200-500 | > 500 |
| Parameters per function | ≤ 3 | 4-5 | > 5 |
| Cyclomatic complexity | ≤ 5 | 6-10 | > 10 |
| Nesting depth | ≤ 3 | 4-5 | > 5 |
| Duplicate code blocks | 0 | 1 | > 1 |
| Comments-to-code ratio | 10-30% | < 10% | > 50% |

---

## PEP 8 Key Rules (Python)

| Category | Rule |
|----------|------|
| Indentation | 4 spaces (not tabs) |
| Line length | Max 79 characters |
| Blank lines | 2 between top-level defs, 1 between methods |
| Imports | One per line; stdlib before third-party |
| Naming | `snake_case` for functions/variables, `PascalCase` for classes, `UPPER_CASE` for constants |
| Whitespace | Spaces around operators; no trailing whitespace |
| Docstrings | Triple-quoted for all public modules, classes, functions |
| Comparisons | Use `is`/`is not` for None; `==`/`!=` for values |

---

## Cyclomatic Complexity

McCabe's cyclomatic complexity = number of linearly independent paths through the code.

**Calculation**: `M = E - N + 2P`
- E = edges in control flow graph
- N = nodes in control flow graph
- P = connected components

**Simplified**: Count 1 + number of decision points (`if`, `elif`, `for`, `while`, `and`, `or`, `except`, `case`)

| Score | Risk | Action |
|-------|------|--------|
| 1-5 | Low | Good |
| 6-10 | Medium | Consider refactoring |
| 11-20 | High | Refactor |
| > 20 | Very High | Must refactor |
