#!/usr/bin/env python
import os
import sys
import uvicorn
from fastapi import FastAPI, HTTPException
from fastapi.middleware.cors import CORSMiddleware
from pydantic import BaseModel
from typing import Optional

# Add project root to sys.path
project_root = os.path.dirname(os.path.abspath(__file__))
if project_root not in sys.path:
    sys.path.append(project_root)

from agents.boolean_agent import BooleanAgent
from agents.code_eval_agent import CodeEvalAgent
from agents.base_agent import BaseAgent

app = FastAPI(title="Agentic AI CS Capstone Server", version="1.0.0")

# Enable CORS for React Dev server
app.add_middleware(
    CORSMiddleware,
    allow_origins=["http://localhost:5173", "http://127.0.0.1:5173"],
    allow_credentials=True,
    allow_methods=["*"],
    allow_headers=["*"],
)

# -------------------------------------------------------------
# Request & Response Schemas
# -------------------------------------------------------------
class ExpressionRequest(BaseModel):
    expr: str

class EquivalenceRequest(BaseModel):
    expr1: str
    expr2: str

class CodeRequest(BaseModel):
    code: str
    language: str = "Python"

class PlagiarismRequest(BaseModel):
    code1: str
    code2: str

class VerifyRequest(BaseModel):
    code: str
    spec: str

class ChatRequest(BaseModel):
    message: str

# Instantiate agents
db_path = os.path.join(project_root, "vector_db.pkl")
boolean_agent = BooleanAgent(db_path=db_path)
code_agent = CodeEvalAgent(db_path=db_path)
orchestrator_agent = BaseAgent(db_path=db_path)

# -------------------------------------------------------------
# Root Endpoint
# -------------------------------------------------------------
@app.get("/")
def read_root():
    return {"message": "Agentic AI CS Capstone API Server is online."}

# -------------------------------------------------------------
# Boolean Agent Endpoints
# -------------------------------------------------------------
@app.post("/api/boolean/parse")
def parse_expression(req: ExpressionRequest):
    try:
        return boolean_agent.parse_expression(req.expr)
    except Exception as e:
        raise HTTPException(status_code=500, detail=str(e))

@app.post("/api/boolean/truth-table")
def generate_truth_table(req: ExpressionRequest):
    try:
        return boolean_agent.generate_truth_table(req.expr)
    except Exception as e:
        raise HTTPException(status_code=500, detail=str(e))

@app.post("/api/boolean/equivalence")
def check_equivalence(req: EquivalenceRequest):
    try:
        return boolean_agent.check_equivalence(req.expr1, req.expr2)
    except Exception as e:
        raise HTTPException(status_code=500, detail=str(e))

@app.post("/api/boolean/simplify")
def simplify_expression(req: ExpressionRequest):
    try:
        return boolean_agent.simplify_expression(req.expr)
    except Exception as e:
        raise HTTPException(status_code=500, detail=str(e))

@app.post("/api/boolean/cnf-dnf")
def convert_cnf_dnf(req: ExpressionRequest):
    try:
        return boolean_agent.convert_cnf_dnf(req.expr)
    except Exception as e:
        raise HTTPException(status_code=500, detail=str(e))

@app.post("/api/boolean/sat")
def sat_solve(req: ExpressionRequest):
    try:
        return boolean_agent.sat_solve(req.expr)
    except Exception as e:
        raise HTTPException(status_code=500, detail=str(e))

@app.post("/api/boolean/kmap")
def kmap_minimize(req: ExpressionRequest):
    try:
        return boolean_agent.kmap_minimize(req.expr)
    except Exception as e:
        raise HTTPException(status_code=500, detail=str(e))

# -------------------------------------------------------------
# Code Evaluation Agent Endpoints
# -------------------------------------------------------------
@app.post("/api/code/syntax")
def syntax_check(req: CodeRequest):
    try:
        return code_agent.syntax_check(req.code, req.language)
    except Exception as e:
        raise HTTPException(status_code=500, detail=str(e))

@app.post("/api/code/logic-bug")
def logic_bug_detect(req: CodeRequest):
    try:
        return code_agent.logic_bug_detect(req.code, req.language)
    except Exception as e:
        raise HTTPException(status_code=500, detail=str(e))

@app.post("/api/code/complexity")
def analyze_complexity(req: CodeRequest):
    try:
        return code_agent.analyze_complexity(req.code, req.language)
    except Exception as e:
        raise HTTPException(status_code=500, detail=str(e))

@app.post("/api/code/edge-cases")
def generate_edge_cases(req: CodeRequest):
    try:
        return code_agent.generate_edge_cases(req.code, req.language)
    except Exception as e:
        raise HTTPException(status_code=500, detail=str(e))

@app.post("/api/code/security")
def security_scan(req: CodeRequest):
    try:
        return code_agent.security_scan(req.code, req.language)
    except Exception as e:
        raise HTTPException(status_code=500, detail=str(e))

@app.post("/api/code/style")
def style_analysis(req: CodeRequest):
    try:
        return code_agent.style_analysis(req.code, req.language)
    except Exception as e:
        raise HTTPException(status_code=500, detail=str(e))

@app.post("/api/code/plagiarism")
def detect_plagiarism(req: PlagiarismRequest):
    try:
        return code_agent.detect_plagiarism(req.code1, req.code2)
    except Exception as e:
        raise HTTPException(status_code=500, detail=str(e))

@app.post("/api/code/verify")
def formal_verify(req: VerifyRequest):
    try:
        return code_agent.formal_verify(req.code, req.spec)
    except Exception as e:
        raise HTTPException(status_code=500, detail=str(e))

# -------------------------------------------------------------
# Orchestrator Chat / Search Endpoints
# -------------------------------------------------------------
@app.post("/api/orchestrate")
def orchestrate_chat(req: ChatRequest):
    try:
        # Heuristic fast routing to bypass planning LLM call on CPU
        msg = req.message.strip()
        msg_lower = msg.lower()
        
        # Check if it looks like a Boolean expression
        # E.g. A AND B, (A OR B), etc.
        has_bool_operators = any(op in msg.upper() for op in ["AND", "OR", "NOT", "IMPLIES", "=>", "⊕"])
        
        domain = "none"
        tool = ""
        arg1 = msg
        arg2 = None
        lang = "Python"
        plan_desc = ""
        
        # Rule-based routing
        import re
        if has_bool_operators and not any(w in msg_lower for w in ["truth table", "table", "sat", "kmap", "karnaugh", "cnf", "dnf", "equivalence", "equivalent"]):
            domain = "boolean"
            tool = "simplify"
            plan_desc = "Heuristic Router: Detected Boolean expression. Routing to simplify tool."
            # Clean keywords
            arg1 = re.sub(r'(?i)simplify', '', msg).strip()
        elif "simplify" in msg_lower and has_bool_operators:
            domain = "boolean"
            tool = "simplify"
            plan_desc = "Heuristic Router: Simplify request detected. Routing to simplify tool."
            arg1 = re.sub(r'(?i)simplify', '', msg).strip()
        elif any(w in msg_lower for w in ["truth table", "truth-table"]):
            domain = "boolean"
            tool = "truth_table"
            plan_desc = "Heuristic Router: Truth Table request detected. Routing to truth table tool."
            arg1 = msg
            for w in ["generate", "build", "truth table", "truth-table", "for", "table"]:
                arg1 = re.sub(r'(?i)' + re.escape(w), '', arg1)
            arg1 = arg1.strip()
        elif any(w in msg_lower for w in ["sat", "satisfy", "satisfiable"]):
            domain = "boolean"
            tool = "sat"
            plan_desc = "Heuristic Router: SAT Solver request detected. Routing to SAT Solver."
            arg1 = msg
            for w in ["solve", "check", "sat", "satisfiability", "for"]:
                arg1 = arg1.replace(w, "").replace(w.capitalize(), "")
            arg1 = arg1.strip()
        elif any(w in msg_lower for w in ["kmap", "karnaugh", "minimize"]):
            domain = "boolean"
            tool = "kmap"
            plan_desc = "Heuristic Router: K-Map minimization request detected. Routing to K-Map minimizer."
            arg1 = msg
            for w in ["minimize", "kmap", "karnaugh", "map", "for"]:
                arg1 = arg1.replace(w, "").replace(w.capitalize(), "")
            arg1 = arg1.strip()
        elif "equivalence" in msg_lower or "equivalent" in msg_lower:
            domain = "boolean"
            tool = "equivalence"
            plan_desc = "Heuristic Router: Equivalence check request detected."
            parts = []
            for sep in [" and ", " vs ", " equivalent to ", " = "]:
                if sep in msg:
                    parts = msg.split(sep)
                    break
            if len(parts) >= 2:
                arg1 = parts[0].replace("check if", "").replace("Check if", "").strip()
                arg2 = parts[1].strip()
            else:
                arg1 = msg
                arg2 = ""
        elif any(w in msg_lower for w in ["complexity", "big o", "big-o"]):
            domain = "code"
            tool = "complexity"
            plan_desc = "Heuristic Router: Code complexity request detected."
            for l in ["java", "c", "javascript", "go", "rust"]:
                if l in msg_lower:
                    lang = l.capitalize()
            arg1 = msg
        elif any(w in msg_lower for w in ["bug", "error", "fault"]):
            domain = "code"
            tool = "logic_bug"
            plan_desc = "Heuristic Router: Bug detection request detected."
            for l in ["java", "c", "javascript", "go", "rust"]:
                if l in msg_lower:
                    lang = l.capitalize()
            arg1 = msg
        else:
            # Fallback to LLM planner if no heuristic matches
            planning_system_prompt = (
                "You are the Master Orchestrator Agent. Analyze the user request and decide which domain "
                "(boolean|code|none) and which sub-tool to invoke. Respond ONLY with valid JSON matching:\n"
                "{\n"
                "  \"domain\": \"boolean|code|none\",\n"
                "  \"tool\": \"string (tool name)\",\n"
                "  \"argument_1\": \"string\",\n"
                "  \"argument_2\": \"string|null\",\n"
                "  \"language\": \"string|null\",\n"
                "  \"plan_description\": \"string\"\n"
                "}"
            )
            plan = orchestrator_agent.call_llm_json(planning_system_prompt, f"User request: {req.message}")
            domain = plan.get("domain", "none")
            tool = plan.get("tool", "")
            arg1 = plan.get("argument_1", "")
            arg2 = plan.get("argument_2", None)
            lang = plan.get("language", "Python")
            plan_desc = plan.get("plan_description", "Answering query using RAG logic.")
        
        # 2. Call the targeted sub-tool or fall back to RAG chat
        if domain == "boolean" and tool:
            if tool == "parse": res = boolean_agent.parse_expression(arg1)
            elif tool == "truth_table": res = boolean_agent.generate_truth_table(arg1)
            elif tool == "equivalence": res = boolean_agent.check_equivalence(arg1, arg2)
            elif tool == "simplify": res = boolean_agent.simplify_expression(arg1)
            elif tool == "cnf_dnf": res = boolean_agent.convert_cnf_dnf(arg1)
            elif tool == "sat": res = boolean_agent.sat_solve(arg1)
            elif tool == "kmap": res = boolean_agent.kmap_minimize(arg1)
            else: res = {"error": f"Unknown tool {tool}"}
            
            return {
                "type": "tool_result",
                "domain": "boolean",
                "tool": tool,
                "plan": plan_desc,
                "result": res
            }
            
        elif domain == "code" and tool:
            if tool == "syntax": res = code_agent.syntax_check(arg1, lang)
            elif tool == "logic_bug": res = code_agent.logic_bug_detect(arg1, lang)
            elif tool == "complexity": res = code_agent.analyze_complexity(arg1, lang)
            elif tool == "edge_cases": res = code_agent.generate_edge_cases(arg1, lang)
            elif tool == "security": res = code_agent.security_scan(arg1, lang)
            elif tool == "style": res = code_agent.style_analysis(arg1, lang)
            elif tool == "plagiarism": res = code_agent.detect_plagiarism(arg1, arg2)
            elif tool == "verify": res = code_agent.formal_verify(arg1, arg2)
            else: res = {"error": f"Unknown tool {tool}"}
            
            return {
                "type": "tool_result",
                "domain": "code",
                "tool": tool,
                "plan": plan_desc,
                "result": res
            }
        else:
            # Fall back to general CS chat with RAG context
            rag_context = orchestrator_agent.retrieve_context(req.message, k=3)
            sys_prompt = (
                "You are a helpful Computer Science assistant specialized in Boolean Logic and Code Evaluation.\n"
                "Use the retrieved RAG context reference materials to answer the user's question accurately.\n\n"
                f"RAG CONTEXT:\n{rag_context}"
            )
            answer = orchestrator_agent.call_llm(sys_prompt, req.message)
            return {
                "type": "chat_response",
                "plan": "No specific agent tool mapped. Generating direct RAG context response.",
                "answer": answer,
                "context": rag_context
            }
    except Exception as e:
        raise HTTPException(status_code=500, detail=str(e))

if __name__ == "__main__":
    uvicorn.run(app, host="127.0.0.1", port=8000)
