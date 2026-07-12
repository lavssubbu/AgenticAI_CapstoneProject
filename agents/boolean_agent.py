#!/usr/bin/env python
import os
import sys
import json

# Add project root to sys.path
project_root = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
if project_root not in sys.path:
    sys.path.append(project_root)

from agents.base_agent import BaseAgent
from agents.boolean.expression_parser import ExpressionParser
from agents.boolean.algebra_engine import BooleanAlgebraEngine

class BooleanAgent(BaseAgent):
    """
    An agent specializing in Boolean Logic tasks. Integrates RAG retrieval to fetch
    grammars, operator precedence, equivalences, truth table guidelines, and SAT rules.
    """
    def __init__(self, model: str = "llama3.2", db_path: str = "vector_db.pkl"):
        super().__init__(model=model, db_path=db_path)
        self.parser_component = ExpressionParser(self)
        self.algebra_engine = BooleanAlgebraEngine(self)

    def _execute_boolean_tool(self, tool_name: str, query: str, system_prompt: str, user_prompt: str) -> dict:
        """Helper to retrieve context, call LLM with JSON format, and return results."""
        # 1. Retrieve RAG Context
        context = self.retrieve_context(query, domain="boolean_logic", k=3)
        
        # 2. Append context to system prompt
        augmented_system_prompt = (
            f"{system_prompt}\n\n"
            f"Here is the relevant reference knowledge from the database:\n"
            f"========================================================\n"
            f"{context}\n"
            f"========================================================\n"
            f"Use this reference to ensure your logical transformations, operator precedence, "
            f"grammars, and notations are mathematically and structurally correct."
        )
        
        # 3. Call LLM
        return self.call_llm_json(augmented_system_prompt, user_prompt)

    def parse_expression(self, expr: str) -> dict:
        """Parses a boolean expression and validates operator precedence."""
        return self.parser_component.parse_expression(expr)

    def generate_truth_table(self, expr: str) -> dict:
        """Generates a truth table for a boolean expression."""
        system_prompt = (
            "You are a Truth Table Generator agent. Generate a complete truth table for the given boolean expression.\n"
            "Respond ONLY with a JSON object matching this schema:\n"
            "{\n"
            "  \"expression\": \"string\",\n"
            "  \"variables\": [\"string\"],\n"
            "  \"headers\": [\"string\"],\n"
            "  \"rows\": [ [true, false, true] ],\n"
            "  \"satisfying_count\": 0,\n"
            "  \"dpll_context\": \"string summarizing if this is satisfiable\"\n"
            "}"
        )
        user_prompt = f"Please generate a truth table for this expression: {expr}"
        return self._execute_boolean_tool("generate_truth_table", f"truth table generation algorithm {expr}", system_prompt, user_prompt)

    def check_equivalence(self, expr1: str, expr2: str) -> dict:
        """Checks if two boolean expressions are logically equivalent."""
        system_prompt = (
            "You are a Logical Equivalence Checker agent. Prove or disprove that two expressions are logically equivalent.\n"
            "Respond ONLY with a JSON object matching this schema:\n"
            "{\n"
            "  \"expression_1\": \"string\",\n"
            "  \"expression_2\": \"string\",\n"
            "  \"is_equivalent\": true|false,\n"
            "  \"proof_method\": \"string (e.g. truth table, algebraic transformation)\",\n"
            "  \"step_by_step_proof\": [\"string\"],\n"
            "  \"counterexample\": {\"var1\": true, \"var2\": false} | null\n"
            "}"
        )
        user_prompt = f"Please check if '{expr1}' and '{expr2}' are logically equivalent."
        return self._execute_boolean_tool("check_equivalence", f"logical equivalence checking equivalence laws {expr1} {expr2}", system_prompt, user_prompt)

    def simplify_expression(self, expr: str) -> dict:
        """Simplifies a boolean expression using algebraic laws."""
        # 1. Parse expression first
        parse_res = self.parser_component.parse_expression(expr)
        
        # If the parse failed, return immediately with error step
        if parse_res.get("is_valid") is False:
            return {
                "original_expression": expr,
                "simplified_expression": expr,
                "steps": [{
                    "step_num": 1,
                    "expression": expr,
                    "law_applied": "None (Invalid Syntax)",
                    "description": "; ".join(parse_res.get("errors", ["Invalid syntax"]))
                }]
            }
            
        # 2. Boolean Algebra Engine coordinates step-by-step law application
        return self.algebra_engine.simplify(expr)

    def convert_cnf_dnf(self, expr: str) -> dict:
        """Converts a boolean expression to CNF and DNF formats."""
        system_prompt = (
            "You are a CNF/DNF Converter agent. Convert the given expression to Conjunctive Normal Form (CNF) and Disjunctive Normal Form (DNF).\n"
            "Respond ONLY with a JSON object matching this schema:\n"
            "{\n"
            "  \"original_expression\": \"string\",\n"
            "  \"cnf\": \"string (e.g., (A OR B) AND (NOT A OR C))\",\n"
            "  \"dnf\": \"string (e.g., (A AND B) OR (NOT A AND C))\",\n"
            "  \"steps_cnf\": [\"string\"],\n"
            "  \"steps_dnf\": [\"string\"]\n"
            "}"
        )
        user_prompt = f"Please convert this expression to CNF and DNF: {expr}"
        return self._execute_boolean_tool("convert_cnf_dnf", f"CNF DNF rules conversion examples {expr}", system_prompt, user_prompt)

    def sat_solve(self, expr: str) -> dict:
        """Solves SAT (Satisfiability) for the expression using DPLL algorithm logic."""
        system_prompt = (
            "You are a SAT Solver agent. Analyze the satisfiability of the given expression using DPLL/CDCL logic.\n"
            "Respond ONLY with a JSON object matching this schema:\n"
            "{\n"
            "  \"expression\": \"string\",\n"
            "  \"is_satisfiable\": true|false,\n"
            "  \"satisfying_assignment\": {\"var1\": true, \"var2\": false} | null,\n"
            "  \"dpll_steps\": [\"string\"],\n"
            "  \"learned_clauses\": [\"string\"] | null\n"
            "}"
        )
        user_prompt = f"Please check satisfiability and solve for this expression: {expr}"
        return self._execute_boolean_tool("sat_solve", f"SAT solving DPLL algorithm CDCL overview {expr}", system_prompt, user_prompt)

    def kmap_minimize(self, expr: str) -> dict:
        """Minimizes the expression using Karnaugh map cell grouping and prime implicants."""
        system_prompt = (
            "You are a Karnaugh Map Minimization agent. Minimize the function using K-map grouping rules.\n"
            "Respond ONLY with a JSON object matching this schema:\n"
            "{\n"
            "  \"expression\": \"string\",\n"
            "  \"kmap_grid_layout\": \"string representation (rows/cols labeled)\",\n"
            "  \"prime_implicants\": [\"string (e.g., A AND NOT B)\"],\n"
            "  \"essential_prime_implicants\": [\"string\"],\n"
            "  \"minimized_expression\": \"string\",\n"
            "  \"grouping_logic\": \"string explanation of the grouping rules applied\"\n"
            "}"
        )
        user_prompt = f"Please perform Karnaugh map minimization for this expression: {expr}"
        return self._execute_boolean_tool("kmap_minimize", f"Karnaugh map layout grouping rules prime implicants {expr}", system_prompt, user_prompt)

if __name__ == "__main__":
    # Test BooleanAgent
    agent = BooleanAgent()
    print("Testing BooleanAgent simplify_expression...")
    try:
        res = agent.simplify_expression("A AND (A OR B)")
        print(json.dumps(res, indent=2))
    except Exception as e:
        print(f"Error testing: {e}")
