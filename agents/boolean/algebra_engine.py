import os
import sys

# Ensure project root is in sys.path
project_root = os.path.dirname(os.path.dirname(os.path.dirname(os.path.abspath(__file__))))
if project_root not in sys.path:
    sys.path.append(project_root)

from agents.boolean.apply_laws import ApplyLaws

class BooleanAlgebraEngine:
    """
    Programmatic engine that orchestrates the execution loop for Boolean simplification.
    """
    def __init__(self, agent):
        self.agent = agent
        self.laws = ApplyLaws(agent)

    def simplify(self, initial_expr: str) -> dict:
        """
        Simplifies a Boolean expression by applying algebraic laws sequentially in a loop.
        """
        current_expr = initial_expr
        steps = []
        step_num = 1
        
        # Max loop iterations to prevent infinite cycles due to LLM variance
        max_loops = 3
        for loop_idx in range(max_loops):
            changed_in_loop = False
            
            # Define the order of laws in the pipeline:
            # 2. Expand (Distributive)
            # 3. Remove duplicates (Idempotent)
            # 4. Complement Law
            # 5. Identity/Null Law
            # 6. Absorption Law
            # 7. Consensus Law
            pipeline = [
                ("Distributive Law", self.laws.distributive),
                ("Idempotent Law", self.laws.idempotent),
                ("Complement Law", self.laws.complement),
                ("Identity/Null Laws", self.laws.identity_null),
                ("Absorption Law", self.laws.absorption),
                ("Consensus Law", self.laws.consensus),
            ]
            
            for law_name, law_func in pipeline:
                try:
                    res = law_func(current_expr)
                    # If the law was successfully applied and changed the expression
                    if res.get("applied") is True:
                        new_expr = res.get("result", "").strip()
                        if new_expr and new_expr.lower() != current_expr.lower():
                            steps.append({
                                "step_num": step_num,
                                "expression": new_expr,
                                "law_applied": law_name,
                                "description": res.get("description", "")
                            })
                            current_expr = new_expr
                            step_num += 1
                            changed_in_loop = True
                except Exception as e:
                    print(f"Error applying {law_name} on '{current_expr}': {e}")
                    # Skip and proceed to next law
                    continue
            
            # If a full pass of all laws yielded no change, the expression has converged
            if not changed_in_loop:
                break
                
        return {
            "original_expression": initial_expr,
            "simplified_expression": current_expr,
            "steps": steps
        }
