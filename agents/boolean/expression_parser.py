import os
import sys

# Ensure project root is in sys.path
project_root = os.path.dirname(os.path.dirname(os.path.dirname(os.path.abspath(__file__))))
if project_root not in sys.path:
    sys.path.append(project_root)

class ExpressionParser:
    """
    Component responsible for tokenizing, validating, and parsing Boolean expressions.
    """
    def __init__(self, agent):
        self.agent = agent

    def parse_expression(self, expr: str) -> dict:
        """
        Parses a boolean expression, validating operator precedence and returning tokens/AST.
        """
        system_prompt = (
            "You are a Boolean Logic Parser agent. Parse the given boolean expression and validate its operator precedence.\n"
            "Respond ONLY with a JSON object matching this schema:\n"
            "{\n"
            "  \"original_expression\": \"string\",\n"
            "  \"is_valid\": true|false,\n"
            "  \"tokens\": [\"string\"],\n"
            "  \"operator_precedence_applied\": [{\"operator\": \"string\", \"precedence_rank\": 1}],\n"
            "  \"parsed_syntax_tree\": \"string representation or diagram of tree\",\n"
            "  \"errors\": [\"string\"]\n"
            "}"
        )
        user_prompt = f"Please parse and validate precedence for this expression: {expr}"
        
        # Retrieve RAG Context
        context = self.agent.retrieve_context(
            f"boolean expression parser operator precedence validation {expr}", 
            domain="boolean_logic", 
            k=3
        )
        
        augmented_system_prompt = (
            f"{system_prompt}\n\n"
            f"Here is the relevant reference knowledge from the database:\n"
            f"========================================================\n"
            f"{context}\n"
            f"========================================================\n"
            f"Use this reference to ensure your logical transformations, operator precedence, "
            f"grammars, and notations are mathematically and structurally correct."
        )
        
        return self.agent.call_llm_json(augmented_system_prompt, user_prompt)
