# Boolean Expression Grammar Specification (BNF/EBNF)

## Overview
This document specifies the formal grammar for boolean expressions accepted by the parser. The grammar supports all standard logical connectives and is designed to enforce correct operator precedence naturally through grammar structure.

---

## EBNF Grammar (Extended Backus-Naur Form)

```ebnf
(* Top-level expression *)
expression     ::= biconditional ;

(* Biconditional / IFF — lowest precedence, left-associative *)
biconditional  ::= implication ( ( '↔' | '<=>' | 'IFF' | 'XNOR' ) implication )* ;

(* Implication — right-associative *)
implication    ::= disjunction ( ( '→' | '=>' | '->' | 'IMPLIES' ) implication )? ;

(* Disjunction / OR *)
disjunction    ::= xor ( ( '∨' | '|' | '||' | 'OR' | 'NOR' ) xor )* ;

(* Exclusive OR *)
xor            ::= conjunction ( ( '⊕' | '^' | 'XOR' ) conjunction )* ;

(* Conjunction / AND *)
conjunction    ::= nand_expr ( ( '∧' | '&' | '&&' | 'AND' ) nand_expr )* ;

(* NAND *)
nand_expr      ::= negation ( ( '↑' | 'NAND' ) negation )* ;

(* Negation / NOT — right-associative, highest precedence unary *)
negation       ::= ( '¬' | '~' | '!' | 'NOT' ) negation
                 | atom ;

(* Atomic unit *)
atom           ::= variable
                 | constant
                 | '(' expression ')' ;

(* Variable: single letter or multi-letter identifier *)
variable       ::= letter ( letter | digit | '_' )* ;

(* Boolean constants *)
constant       ::= '1' | '0' | 'TRUE' | 'FALSE' | 'T' | 'F' ;

(* Terminals *)
letter         ::= 'A' | 'B' | ... | 'Z' | 'a' | 'b' | ... | 'z' ;
digit          ::= '0' | '1' | ... | '9' ;
```

---

## BNF Grammar (Standard Backus-Naur Form)

```bnf
<expression>    ::= <biconditional>

<biconditional> ::= <implication>
                  | <biconditional> <iff-op> <implication>

<implication>   ::= <disjunction>
                  | <disjunction> <implies-op> <implication>

<disjunction>   ::= <xor>
                  | <disjunction> <or-op> <xor>

<xor>           ::= <conjunction>
                  | <xor> <xor-op> <conjunction>

<conjunction>   ::= <nand>
                  | <conjunction> <and-op> <nand>

<nand>          ::= <negation>
                  | <nand> <nand-op> <negation>

<negation>      ::= <atom>
                  | <not-op> <negation>

<atom>          ::= <variable>
                  | <constant>
                  | "(" <expression> ")"

<variable>      ::= <letter> | <letter> <identifier-rest>
<identifier-rest> ::= <letter> | <digit> | "_" | <identifier-rest> <letter>
                    | <identifier-rest> <digit> | <identifier-rest> "_"

<constant>      ::= "0" | "1" | "TRUE" | "FALSE" | "T" | "F"
<letter>        ::= [A-Za-z]
<digit>         ::= [0-9]

<not-op>        ::= "¬" | "~" | "!" | "NOT"
<and-op>        ::= "∧" | "&" | "&&" | "AND"
<nand-op>       ::= "↑" | "NAND"
<xor-op>        ::= "⊕" | "^" | "XOR"
<or-op>         ::= "∨" | "|" | "||" | "OR" | "NOR"
<implies-op>    ::= "→" | "=>" | "->" | "IMPLIES"
<iff-op>        ::= "↔" | "<=>" | "IFF" | "XNOR"
```

---

## Operator Tokens

### Operator Token Table

| Token Category | Accepted Symbols | Notes |
|----------------|-----------------|-------|
| NOT | `¬`, `~`, `!`, `NOT` | Unary prefix only |
| AND | `∧`, `&`, `&&`, `AND` | Infix binary |
| NAND | `↑`, `NAND` | Infix binary |
| XOR | `⊕`, `^`, `XOR` | Infix binary, `^` may conflict with some notations |
| OR | `∨`, `\|`, `\|\|`, `OR` | Infix binary |
| NOR | `↓`, `NOR` | Infix binary |
| IMPLIES | `→`, `=>`, `->`, `IMPLIES` | Infix binary, right-associative |
| IFF | `↔`, `<=>`, `IFF`, `XNOR` | Infix binary |

### Constant Tokens

| Token | Value |
|-------|-------|
| `TRUE`, `T`, `1` | Boolean true |
| `FALSE`, `F`, `0` | Boolean false |

---

## Tokenizer (Lexer) Rules

### Token Types
```
TOKEN_NOT       : ¬ | ~ | ! | \bNOT\b
TOKEN_AND       : ∧ | && | & | \bAND\b
TOKEN_NAND      : ↑ | \bNAND\b
TOKEN_XOR       : ⊕ | \bXOR\b  (note: ^ excluded to avoid confusion)
TOKEN_OR        : ∨ | \|\| | \| | \bOR\b
TOKEN_NOR       : ↓ | \bNOR\b
TOKEN_IMPLIES   : → | => | ->  | \bIMPLIES\b
TOKEN_IFF       : ↔ | <=> | \bIFF\b | \bXNOR\b
TOKEN_LPAREN    : (
TOKEN_RPAREN    : )
TOKEN_VAR       : [A-Za-z][A-Za-z0-9_]*  (not matching reserved words)
TOKEN_CONST     : TRUE | FALSE | T | F | 1 | 0
TOKEN_WHITESPACE: [ \t\n\r]+  (skip)
TOKEN_EOF       : end of input
```

### Reserved Words (cannot be used as variable names)
```
AND, OR, NOT, XOR, NAND, NOR, IMPLIES, IFF, XNOR, TRUE, FALSE, T, F
```

---

## Parser Algorithm: Recursive Descent

```
function parse_expression():
    return parse_biconditional()

function parse_biconditional():
    left = parse_implication()
    while current_token in {IFF, XNOR, ↔, <=>}:
        op = consume()
        right = parse_implication()
        left = BinaryNode(IFF, left, right)
    return left

function parse_implication():
    left = parse_disjunction()
    if current_token in {IMPLIES, →, =>, ->}:
        op = consume()
        right = parse_implication()  # Right-recursive for right-associativity
        return BinaryNode(IMPLIES, left, right)
    return left

function parse_disjunction():
    left = parse_xor()
    while current_token in {OR, ∨, |, ||, NOR, ↓}:
        op = consume()
        right = parse_xor()
        left = BinaryNode(OR, left, right)
    return left

function parse_xor():
    left = parse_conjunction()
    while current_token in {XOR, ⊕}:
        op = consume()
        right = parse_conjunction()
        left = BinaryNode(XOR, left, right)
    return left

function parse_conjunction():
    left = parse_nand()
    while current_token in {AND, ∧, &, &&}:
        op = consume()
        right = parse_nand()
        left = BinaryNode(AND, left, right)
    return left

function parse_nand():
    left = parse_negation()
    while current_token in {NAND, ↑}:
        op = consume()
        right = parse_negation()
        left = BinaryNode(NAND, left, right)
    return left

function parse_negation():
    if current_token in {NOT, ¬, ~, !}:
        op = consume()
        operand = parse_negation()  # Right-recursive for chaining ¬¬A
        return UnaryNode(NOT, operand)
    return parse_atom()

function parse_atom():
    if current_token == LPAREN:
        consume(LPAREN)
        expr = parse_expression()
        consume(RPAREN)
        return expr
    elif current_token == TOKEN_VAR:
        name = current_token.value
        consume()
        return VariableNode(name)
    elif current_token == TOKEN_CONST:
        val = current_token.value in {TRUE, T, 1}
        consume()
        return ConstantNode(val)
    else:
        raise ParseError("Expected variable, constant, or '('")
```

---

## AST Node Types

```
Node Types:
  VariableNode(name: string)
  ConstantNode(value: bool)
  UnaryNode(operator: NOT, operand: Node)
  BinaryNode(operator: AND|OR|XOR|NAND|NOR|IMPLIES|IFF, left: Node, right: Node)
```

---

## Grammar Ambiguity Notes

1. **No ambiguity** — The grammar is unambiguous by design through precedence encoding in grammar rules.
2. **NOR token conflict** — `NOR` as an infix operator and `OR` share the same grammar rule level; the NOR token should produce a NOT(OR(...)) node.
3. **Single-character `^`** — May conflict with exponentiation in some contexts; prefer `⊕` or `XOR` keyword.
4. **Single-character `|`** — May conflict with bitwise OR; `||` or `∨` preferred for clarity.
