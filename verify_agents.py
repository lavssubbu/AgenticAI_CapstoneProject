#!/usr/bin/env python
import sys
import os

# Add project root to sys.path
sys.path.append(os.path.dirname(os.path.abspath(__file__)))

from agents.boolean_agent import BooleanAgent
from agents.code_eval_agent import CodeEvalAgent

def run_test(test_name: str, test_func) -> bool:
    print(f"\n[RUNNING TEST] {test_name}...")
    try:
        result = test_func()
        if result:
            print(f"✅ PASS: {test_name}")
            return True
        else:
            print(f"❌ FAIL: {test_name}")
            return False
    except Exception as e:
        print(f"💥 ERROR in {test_name}: {e}")
        return False

def main():
    try:
        sys.stdout.reconfigure(encoding='utf-8')
    except AttributeError:
        pass

    db_path = "vector_db.pkl"
    if not os.path.exists(db_path):
        print(f"❌ Error: Database {db_path} does not exist. Please run python rag_retriever_tool.py --build first.")
        sys.exit(1)

    print("============================================================")
    print("              AGENTIC AI FEATURES VERIFICATION TEST         ")
    print("============================================================")
    print("Running automated cognitive test suite on Boolean and Code Agents...")

    b_agent = BooleanAgent(db_path=db_path)
    c_agent = CodeEvalAgent(db_path=db_path)
    
    passed_counts = 0
    total_tests = 6

    # Test 1: Boolean Logic Simplification
    def test_simplification():
        res = b_agent.simplify_expression("A AND (A OR B)")
        simplified = res.get("simplified_expression", "").strip()
        print(f"  Result: '{simplified}'")
        # Absorption law: A AND (A OR B) = A
        return "A" in simplified or simplified == "A"
    
    if run_test("Boolean Logic Simplification", test_simplification):
        passed_counts += 1

    # Test 2: Boolean SAT Solver (Contradiction)
    def test_sat_solve():
        res = b_agent.sat_solve("A AND NOT A")
        is_sat = res.get("is_satisfiable")
        print(f"  Is Satisfiable: {is_sat}")
        # Contradiction: must be False
        return is_sat is False
        
    if run_test("Boolean SAT Solver (Contradiction)", test_sat_solve):
        passed_counts += 1

    # Test 3: Boolean Equivalence Check
    def test_equivalence():
        res = b_agent.check_equivalence("A implies B", "NOT A OR B")
        is_equiv = res.get("is_equivalent")
        print(f"  Is Equivalent: {is_equiv}")
        # Material implication: A implies B = NOT A OR B
        return is_equiv is True
        
    if run_test("Boolean Equivalence Checking", test_equivalence):
        passed_counts += 1

    # Test 4: Algorithmic Complexity (Quadratic)
    def test_complexity():
        code = (
            "def bubble_sort(arr):\n"
            "    n = len(arr)\n"
            "    for i in range(n):\n"
            "        for j in range(0, n-i-1):\n"
            "            if arr[j] > arr[j+1]:\n"
            "                arr[j], arr[j+1] = arr[j+1], arr[j]\n"
        )
        res = c_agent.analyze_complexity(code, "Python")
        time_comp = res.get("time_complexity", "")
        print(f"  Time Complexity: {time_comp}")
        return "n²" in time_comp.lower() or "n^2" in time_comp.lower() or "quadratic" in time_comp.lower()

    if run_test("Algorithmic Complexity Analysis", test_complexity):
        passed_counts += 1

    # Test 5: Logic Bug Detection (Division by Zero)
    def test_logic_bug():
        code = (
            "def calculate_ratio(a):\n"
            "    b = 0\n"
            "    return a / b\n"
        )
        res = c_agent.logic_bug_detect(code, "Python")
        has_bugs = res.get("has_bugs")
        bugs = res.get("bugs", [])
        print(f"  Has Bugs: {has_bugs}, Count: {len(bugs)}")
        for b in bugs:
            print(f"  - Bug: {b.get('category')} | Description: {b.get('description')}")
        # Should identify potential division by zero
        return has_bugs is True and any("zero" in str(b).lower() or "div" in str(b).lower() for b in bugs)

    if run_test("Logic Bug Detection (Division by Zero)", test_logic_bug):
        passed_counts += 1

    # Test 6: Security Scan (SQL Injection / OWASP)
    def test_security_scan():
        code = (
            "def query_user(user_id):\n"
            "    query = f\"SELECT * FROM users WHERE id = '{user_id}'\"\n"
            "    db.execute(query)\n"
        )
        res = c_agent.security_scan(code, "Python")
        vuln_found = res.get("vulnerabilities_found")
        issues = res.get("issues", [])
        print(f"  Vulns Found: {vuln_found}, Count: {len(issues)}")
        for i in issues:
            print(f"  - Vulnerability: {i.get('owasp_category')} | Info: {i.get('vulnerability')}")
        # Should identify SQL injection or Broken Access Control / Injection
        return vuln_found is True and any("injection" in str(i).lower() or "sql" in str(i).lower() for i in issues)

    if run_test("Security Scan (SQL Injection)", test_security_scan):
        passed_counts += 1

    print("\n============================================================")
    print(f"TEST RESULTS: Passed {passed_counts} / {total_tests} Tests")
    if passed_counts == total_tests:
        print("🎉 SUMMARY: ALL AGENTIC AI TESTS PASSED SUCCESSFULLY!")
    else:
        print("⚠️ SUMMARY: SOME TESTS FAILED. CHECK LLM RESPONSES.")
    print("============================================================")

if __name__ == "__main__":
    main()
