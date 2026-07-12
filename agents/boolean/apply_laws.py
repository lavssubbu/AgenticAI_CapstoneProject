import os
import sys

# Ensure project root is in sys.path
project_root = os.path.dirname(os.path.dirname(os.path.dirname(os.path.abspath(__file__))))
if project_root not in sys.path:
    sys.path.append(project_root)

class ApplyLaws:
    """
    Component containing targeted methods to apply individual logical laws.
    Supports both Logical (AND, OR, NOT) and Algebraic (+, *, juxtaposition, ') notations.
    """
    def __init__(self, agent):
        self.agent = agent

    def _apply_law(self, expr: str, law_name: str, system_instruction: str) -> dict:
        system_prompt = (
            f"You are a strict, mathematically precise Boolean logic sub-agent specializing ONLY in the {law_name}.\n"
            "CRITICAL RULES:\n"
            f"1. You must check if the expression contains terms that can be simplified using the {law_name}.\n"
            f"2. Specific instructions for this law:\n{system_instruction}\n"
            "3. If the expression does NOT contain patterns where this specific law is applicable, you MUST set 'applied' to false, return the input expression exactly in 'result', and describe in 'description' that the law is not applicable.\n"
            "4. DO NOT force the application of this law if the necessary conditions are not met. DO NOT make up negations or constants if they do not exist in the input expression. Be extremely literal.\n\n"
            "Respond ONLY with a JSON object matching this schema:\n"
            "{\n"
            "  \"original\": \"string\",\n"
            "  \"result\": \"string\",\n"
            "  \"applied\": true|false,\n"
            "  \"description\": \"string explaining how the law was applied, or why it is not applicable\"\n"
            "}"
        )
        user_prompt = f"Apply {law_name} to this expression: {expr}"
        
        # Retrieve context from RAG
        context = self.agent.retrieve_context(
            f"boolean logic algebra laws {law_name} {expr}", 
            domain="boolean_logic", 
            k=2
        )
        
        augmented_system_prompt = (
            f"{system_prompt}\n\n"
            f"Reference context:\n"
            f"========================================================\n"
            f"{context}\n"
            f"========================================================\n"
        )
        return self.agent.call_llm_json(augmented_system_prompt, user_prompt)

    def distributive(self, expr: str) -> dict:
        instruction = (
            "Search for terms to expand or factor using the Distributive Law.\n"
            "This applies to both logical notations (AND, OR, NOT) and algebraic notations (+ for OR, * or juxtaposition for AND, and ' or ~ for NOT).\n"
            "Logical Expansion: A AND (B OR C) => (A AND B) OR (A AND C)\n"
            "Algebraic Expansion: A(B + C) => AB + AC  or  (A + B)(A + C) => A + BC\n"
            "Logical Factoring: (A AND B) OR (A AND C) => A AND (B OR C)\n"
            "Algebraic Factoring: AB + AC => A(B + C)  or  A + AB => A(1 + B) => A\n"
            "If no distributive pattern exists, you MUST set 'applied' to false and return the original expression."
        )
        return self._apply_law(expr, "Distributive Law", instruction)

    def idempotent(self, expr: str) -> dict:
        instruction = (
            "Search for duplicate variables or identical sub-expressions directly connected by the same operator (e.g., A AND A, A OR A, A + A, A * A).\n"
            "Logical: Simplify A AND A => A, and A OR A => A.\n"
            "Algebraic: Simplify A + A => A, and A * A => A (or AA => A).\n"
            "If there are no duplicates directly connected by AND, OR, *, or +, you MUST set 'applied' to false and return the original expression."
        )
        return self._apply_law(expr, "Idempotent Law", instruction)

    def complement(self, expr: str) -> dict:
        instruction = (
            "Search for a variable and its direct negation combined by AND/OR or algebraic operator (e.g., A AND NOT A, A OR NOT A, A + A', A * A', A + ~A, A * ~A).\n"
            "Logical: Simplify A AND NOT A => False, and A OR NOT A => True.\n"
            "Algebraic: Simplify A * A' (or AA') => 0, and A + A' => 1.\n"
            "If there are no terms containing a variable and its complement (like NOT A or A'), you MUST set 'applied' to false and return the original expression. DO NOT invent false/negated variables."
        )
        return self._apply_law(expr, "Complement Law", instruction)

    def identity_null(self, expr: str) -> dict:
        instruction = (
            "Search for logical constants (True/False or 1/0) combined with variables.\n"
            "Logical: A OR False => A; A AND True => A; A OR True => True; A AND False => False.\n"
            "Algebraic: A + 0 => A; A * 1 => A; A + 1 => 1; A * 0 => 0.\n"
            "If there are no logical or numeric constants in the input, you MUST set 'applied' to false and return the original expression."
        )
        return self._apply_law(expr, "Identity/Null Laws", instruction)

    def absorption(self, expr: str) -> dict:
        instruction = (
            "Search for absorption patterns:\n"
            "Logical: A OR (A AND B) => A; A AND (A OR B) => A; A OR (NOT A AND B) => A OR B.\n"
            "Algebraic: A + AB => A; A(A + B) => A; A + A'B => A + B.\n"
            "If no absorption patterns exist in the expression, you MUST set 'applied' to false and return the original expression."
        )
        return self._apply_law(expr, "Absorption Law", instruction)

    def consensus(self, expr: str) -> dict:
        instruction = (
            "Search for consensus pattern:\n"
            "Logical: (A AND B) OR (NOT A AND C) OR (B AND C) => (A AND B) OR (NOT A AND C).\n"
            "Algebraic: AB + A'C + BC => AB + A'C.\n"
            "If no consensus pattern exists, you MUST set 'applied' to false and return the original expression."
        )
        return self._apply_law(expr, "Consensus Law", instruction)
