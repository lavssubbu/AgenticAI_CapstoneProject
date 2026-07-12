#!/usr/bin/env python
import os
import sys
import json

# Add project root to sys.path
project_root = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
if project_root not in sys.path:
    sys.path.append(project_root)

from agents.base_agent import BaseAgent

class CodeEvalAgent(BaseAgent):
    """
    An agent specializing in Code Evaluation tasks. Integrates RAG retrieval to fetch
    language matrices, bug taxonomies, Big-O references, security checklists, and style criteria.
    """
    def __init__(self, model: str = "llama3.2", db_path: str = "vector_db.pkl"):
        super().__init__(model=model, db_path=db_path)

    def _execute_code_tool(self, tool_name: str, query: str, system_prompt: str, user_prompt: str) -> dict:
        """Helper to retrieve code evaluation context, call LLM, and return JSON."""
        # 1. Retrieve RAG Context
        context = self.retrieve_context(query, domain="code_evaluation", k=3)
        
        # 2. Append context to system prompt
        augmented_system_prompt = (
            f"{system_prompt}\n\n"
            f"Here is the relevant reference knowledge from the database:\n"
            f"========================================================\n"
            f"{context}\n"
            f"========================================================\n"
            f"Use this reference to ensure your code review, complexity analysis, security scanner, "
            f"style check, and verification guidelines align perfectly with standard industry guidelines."
        )
        
        # 3. Call LLM
        return self.call_llm_json(augmented_system_prompt, user_prompt)

    def syntax_check(self, code: str, language: str) -> dict:
        """Checks the code snippet for syntax errors and provides fixes."""
        system_prompt = (
            "You are a syntax validator agent. Analyze the code for syntax/compilation issues.\n"
            "Respond ONLY with a JSON object matching this schema:\n"
            "{\n"
            "  \"language\": \"string\",\n"
            "  \"is_valid\": true|false,\n"
            "  \"errors\": [\n"
            "    {\"error_type\": \"string\", \"line_num\": 1, \"column\": 1, \"error_message\": \"string\", \"pattern_matched\": \"string\", \"suggested_fix\": \"string\"}\n"
            "  ]\n"
            "}"
        )
        user_prompt = f"Language: {language}\nCode:\n{code}"
        return self._execute_code_tool("syntax_check", f"syntax checking common errors {language} syntax {code[:100]}", system_prompt, user_prompt)

    def logic_bug_detect(self, code: str, language: str) -> dict:
        """Scans code for logic bugs like infinite loops, out-of-bounds, or null pointer dereferences."""
        system_prompt = (
            "You are a logic bug detector agent. Scan the code for bugs, wrong loop terminations, null pointers, division by zero, or memory leaks.\n"
            "CRITICAL: Do NOT copy or output the example bugs, categories, or snippets from the reference knowledge database. "
            "The reference database is only to help you categorize and describe bugs that you find in the actual code snippet.\n"
            "If the code has no bugs, set \"has_bugs\" to false and \"bugs\" to [].\n"
            "Respond ONLY with a JSON object matching this schema:\n"
            "{\n"
            "  \"has_bugs\": true|false,\n"
            "  \"bugs\": [\n"
            "    {\"category\": \"string\", \"description\": \"string\", \"severity\": \"high|medium|low\", \"impact\": \"string\", \"fix\": \"string\"}\n"
            "  ]\n"
            "}"
        )
        user_prompt = f"Language: {language}\nCode:\n{code}"
        return self._execute_code_tool("logic_bug_detect", f"logic bug detection bug taxonomy loop null dereference {language} {code[:100]}", system_prompt, user_prompt)

    def analyze_complexity(self, code: str, language: str) -> dict:
        """Estimates time and space complexity in Big-O notation."""
        system_prompt = (
            "You are a complexity analyzer agent. Estimate the time and space complexity (Big-O) of the code.\n"
            "Respond ONLY with a JSON object matching this schema:\n"
            "{\n"
            "  \"time_complexity\": \"string (e.g. O(n log n))\",\n"
            "  \"space_complexity\": \"string (e.g. O(1))\",\n"
            "  \"explanation\": \"string explaining loop patterns, recursive calls, or auxiliary structures\",\n"
            "  \"worst_case\": \"string\",\n"
            "  \"best_case\": \"string\",\n"
            "  \"optimizations\": [\"string\"]\n"
            "}"
        )
        user_prompt = f"Language: {language}\nCode:\n{code}"
        return self._execute_code_tool("analyze_complexity", f"complexity analysis Big-O reference guide detection loops {language} {code[:100]}", system_prompt, user_prompt)

    def generate_edge_cases(self, code: str, language: str) -> dict:
        """Generates equivalence partitions and extreme boundary test cases."""
        system_prompt = (
            "You are an edge case generator agent. Create equivalence partitions and identify boundary values for testing.\n"
            "Respond ONLY with a JSON object matching this schema:\n"
            "{\n"
            "  \"equivalence_partitions\": [\n"
            "    {\"partition_name\": \"string\", \"range\": \"string\", \"expected_behavior\": \"string\"}\n"
            "  ],\n"
            "  \"edge_cases\": [\n"
            "    {\"case_name\": \"string\", \"input_value\": \"string\", \"why_it_matters\": \"string\", \"expected_output\": \"string\"}\n"
            "  ]\n"
            "}"
        )
        user_prompt = f"Language: {language}\nCode:\n{code}"
        return self._execute_code_tool("generate_edge_cases", f"edge case testing taxonomy boundary values partitions {language} {code[:100]}", system_prompt, user_prompt)

    def security_scan(self, code: str, language: str) -> dict:
        """Scans for OWASP vulnerabilities like injection, poor encryption, or hardcoded credentials."""
        system_prompt = (
            "You are a security vulnerability scanner agent. Detect flaws and map them to OWASP Top 10 vulnerabilities.\n"
            "Respond ONLY with a JSON object matching this schema:\n"
            "{\n"
            "  \"vulnerabilities_found\": true|false,\n"
            "  \"issues\": [\n"
            "    {\"owasp_category\": \"string (e.g., A01:2021-Broken Access Control)\", \"vulnerability\": \"string\", \"description\": \"string\", \"risk_level\": \"high|medium|low\", \"remediation\": \"string\"}\n"
            "  ]\n"
            "}"
        )
        user_prompt = f"Language: {language}\nCode:\n{code}"
        return self._execute_code_tool("security_scan", f"security vulnerability scanning OWASP Top 10 secure patterns {language} {code[:100]}", system_prompt, user_prompt)

    def style_analysis(self, code: str, language: str) -> dict:
        """Evaluates style, formatting, smells, naming conventions, and readability rules."""
        system_prompt = (
            "You are a code style analyzer agent. Evaluate formatting, naming, complexity smells, and standards like PEP 8.\n"
            "Respond ONLY with a JSON object matching this schema:\n"
            "{\n"
            "  \"score\": 0, \n"
            "  \"style_violations\": [\n"
            "    {\"line_num\": 1, \"rule_violated\": \"string\", \"description\": \"string\", \"fix\": \"string\"}\n"
            "  ],\n"
            "  \"code_smells\": [\n"
            "    {\"smell_type\": \"string (e.g. God Object, Long Method)\", \"description\": \"string\", \"refactoring_suggestion\": \"string\"}\n"
            "  ]\n"
            "}"
        )
        user_prompt = f"Language: {language}\nCode:\n{code}"
        return self._execute_code_tool("style_analysis", f"code style analysis smells god object PEP 8 ESLint {language} {code[:100]}", system_prompt, user_prompt)

    def detect_plagiarism(self, code1: str, code2: str) -> dict:
        """Compares two code snippets to evaluate similarity, lexical copy, or structure copy."""
        system_prompt = (
            "You are a code plagiarism detector agent. Analyze similarity, syntax copy, structural renames, or duplication.\n"
            "Respond ONLY with a JSON object matching this schema:\n"
            "{\n"
            "  \"similarity_score\": 0.0,\n"
            "  \"plagiarism_type\": \"Type 1 (Exact)|Type 2 (Rename)|Type 3 (Structural)|None\",\n"
            "  \"identical_code_blocks\": [\n"
            "    {\"code_snippet_1\": \"string\", \"code_snippet_2\": \"string\", \"lines_in_1\": \"string\", \"lines_in_2\": \"string\"}\n"
            "  ],\n"
            "  \"indicators\": [\"string\"]\n"
            "}"
        )
        user_prompt = f"Code Snippet 1:\n{code1}\n\nCode Snippet 2:\n{code2}"
        return self._execute_code_tool("detect_plagiarism", f"plagiarism detection methods structural lexical similarity copy {code1[:100]}", system_prompt, user_prompt)

    def formal_verify(self, code: str, spec: str) -> dict:
        """Assists in formal verification by identifying invariants and preconditions."""
        system_prompt = (
            "You are a formal verification assistant agent. Deduce invariants and construct a Hoare logic proof outline.\n"
            "Respond ONLY with a JSON object matching this schema:\n"
            "{\n"
            "  \"precondition\": \"string (e.g., {x >= 0})\",\n"
            "  \"postcondition\": \"string (e.g., {y = sum(x)})\",\n"
            "  \"loop_invariants\": [\"string\"],\n"
            "  \"hoare_rules_applied\": [\"string\"],\n"
            "  \"proof_steps\": [\"string\"],\n"
            "  \"verification_status\": \"proven|unproven|violated\"\n"
            "}"
        )
        user_prompt = f"Specification: {spec}\nCode:\n{code}"
        return self._execute_code_tool("formal_verify", f"formal verification Hoare logic triple loop invariant rules {spec} {code[:100]}", system_prompt, user_prompt)

if __name__ == "__main__":
    # Test CodeEvalAgent
    agent = CodeEvalAgent()
    print("Testing CodeEvalAgent analyze_complexity...")
    test_code = (
        "def find_duplicates(arr):\n"
        "    duplicates = []\n"
        "    for i in range(len(arr)):\n"
        "        for j in range(i + 1, len(arr)):\n"
        "            if arr[i] == arr[j] and arr[i] not in duplicates:\n"
        "                duplicates.append(arr[i])\n"
        "    return duplicates"
    )
    try:
        res = agent.analyze_complexity(test_code, "Python")
        print(json.dumps(res, indent=2))
    except Exception as e:
        print(f"Error testing: {e}")
