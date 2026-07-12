#!/usr/bin/env python
import os
import sys
from rag_pipeline.semantic_search_tool import semantic_search
from rag_pipeline.context_builder_tool import build_context

def run_test_query(query: str, domain: str = None, k: int = 3) -> list[dict]:
    filter_dict = {"domain": domain} if domain else None
    results = semantic_search(query, k=k, filter_dict=filter_dict)
    
    print(f"\nQUERY: '{query}'" + (f" (Filtered to: {domain})" if domain else ""))
    print("-" * 60)
    if not results:
        print("  ❌ No results found!")
        return []
        
    for idx, res in enumerate(results):
        meta = res["metadata"]
        print(f"  Match #{idx+1}: Score: {res['score']:.4f} | Path: {meta['file_path']}")
        
    return results

def main():
    try:
        sys.stdout.reconfigure(encoding='utf-8')
    except AttributeError:
        pass

    db_path = "vector_db.pkl"
    if not os.path.exists(db_path):
        print(f"❌ Error: Database {db_path} does not exist. Run 'python rag_retriever_tool.py --build' first.")
        sys.exit(1)
        
    print("============================================================")
    print("                  RAG SYSTEM VERIFICATION TEST              ")
    print("============================================================")
    
    all_tests_passed = True
    
    # Test 1: Boolean Logic Retrieval
    print("\n[TEST 1] Testing Boolean Logic Retrieval...")
    query1 = "What are the rules for Karnaugh map cell grouping?"
    results1 = run_test_query(query1, domain="boolean_logic", k=3)
    if results1 and any("karnaugh" in r["metadata"]["file_path"] for r in results1):
        print("  ✅ PASS: Successfully retrieved Karnaugh map grouping guidelines.")
    else:
        print("  ❌ FAIL: Could not find Karnaugh map documents in top results.")
        all_tests_passed = False
        
    # Test 2: Code Evaluation Retrieval
    print("\n[TEST 2] Testing Code Evaluation Retrieval...")
    query2 = "What are the rules of Hoare Logic for while loops?"
    results2 = run_test_query(query2, domain="code_evaluation", k=3)
    if results2 and any("formal_verification" in r["metadata"]["file_path"] for r in results2):
        print("  ✅ PASS: Successfully retrieved Hoare logic loop invariant information.")
    else:
        print("  ❌ FAIL: Could not find Hoare logic documents in top results.")
        all_tests_passed = False
        
    # Test 3: Metadata Domain Filtering
    print("\n[TEST 3] Testing Metadata Domain Isolation...")
    query3 = "DPLL algorithm"
    # Search in boolean_logic
    logic_results = run_test_query(query3, domain="boolean_logic", k=3)
    # Search in code_evaluation
    code_results = run_test_query(query3, domain="code_evaluation", k=3)
    
    logic_ok = all(r["metadata"]["domain"] == "boolean_logic" for r in logic_results) if logic_results else False
    code_ok = all(r["metadata"]["domain"] == "code_evaluation" for r in code_results) if code_results else True # may be empty
    
    if logic_ok and code_ok:
        print("  ✅ PASS: Metadata filtering correctly isolates domain searches.")
    else:
        print(f"  ❌ FAIL: Metadata filtering issues. Logic OK: {logic_ok}, Code OK: {code_ok}")
        all_tests_passed = False
        
    # Test 4: Context Builder Integration
    print("\n[TEST 4] Testing Context Builder Integration...")
    query4 = "Explain CDCL restarts"
    results4 = semantic_search(query4, k=2)
    if results4:
        context = build_context(results4, max_tokens=1000)
        print("\nGenerated Prompt Context Snippet:")
        print(context[:400] + "...\n")
        if "CDCL" in context or "Conflict-Driven" in context or "restart" in context.lower():
            print("  ✅ PASS: Context Builder formatted relevant CDCL chunks correctly.")
        else:
            print("  ❌ FAIL: Context did not contain relevant CDCL terminology.")
            all_tests_passed = False
    else:
        print("  ❌ FAIL: No chunks retrieved to build context.")
        all_tests_passed = False
        
    print("\n============================================================")
    if all_tests_passed:
        print("🎉 SUMMARY: ALL VERIFICATION TESTS PASSED SUCCESSFULLY!")
    else:
        print("❌ SUMMARY: SOME VERIFICATION TESTS FAILED. CHECK SYSTEM LOGS.")
    print("============================================================")

if __name__ == "__main__":
    main()
