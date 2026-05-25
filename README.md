# LogicValidator – AI-Powered Logic & Code Evaluation Platform

LogicValidator is an AI-assisted educational platform designed to evaluate boolean expressions, truth tables, logic proofs, and student code submissions using modern AI technologies such as:

- Retrieval-Augmented Generation (RAG)
- Agentic AI
- MCP (Model Context Protocol)
- Multi-Agent Orchestration
- AI-Based Educational Feedback

The system helps students understand logical reasoning and programming concepts through step-by-step explanations, automated debugging, intelligent tutoring, and adaptive assessment systems.

---
# Features

## Boolean Logic Evaluation
- Boolean expression parsing
- Truth table generation
- Logical equivalence checking
- Expression simplification
- CNF/DNF conversion
- Operator precedence validation
- SAT solving
- Karnaugh map minimization

---

## Code Evaluation System
- Multi-language code evaluation
- Syntax checking
- Logic bug detection
- Complexity analysis
- Edge case testing
- Security vulnerability scanning
- Code style analysis
- Plagiarism detection
- Formal verification

---

## Educational AI Features
- Beginner-friendly explanations
- AI tutor assistance
- Hints-on-demand
- Adaptive difficulty engine
- Learning gap detection
- Personalized feedback generation
- Progress tracking
---
## Faculty Productivity Tools
- Auto quiz generation
- Question bank creation
- Batch grading
- AI-generated rubrics
- Classroom analytics
- CSV report generation
- Multiple exam version generation

---

## Digital Electronics Support
- Logic gate simulation
- Waveform generation
- Boolean-to-circuit conversion
- K-map visualization
- Sequential circuit simulation
---

# System Architecture

```text
                    ┌─────────────────────────┐
                    │      Frontend UI        │
                    │ React / Angular         │
                    └──────────┬──────────────┘
                               │
                               ▼
                    ┌─────────────────────────┐
                    │     API Gateway         │
                    │ FastAPI Backend         │
                    └──────────┬──────────────┘
                               │
                    ┌─────────────────────────┐
                    │   Supervisor Agent      │
                    │ (Task Orchestrator)     │
                    └──────────┬──────────────┘
                               │
      ┌────────────────────────┼────────────────────────┐
      ▼                        ▼                        ▼
 Logic Agents            Code Evaluation         Educational Agents
                               Agents
      │                        │                        │
      └────────────────────────┼────────────────────────┘
                               ▼
                    ┌─────────────────────────┐
                    │     MCP Tool Layer      │
                    └──────────┬──────────────┘
                               ▼
                    ┌─────────────────────────┐
                    │       RAG System        │
                    │ ChromaDB + Embeddings   │
                    └──────────┬──────────────┘
                               ▼
                    ┌─────────────────────────┐
                    │      LLM Reasoner       │
                    └─────────────────────────┘
```

---

# Tech Stack
## Frontend
- React
- Angular
- Tailwind CSS
## Backend
- FastAPI
- Python
## AI Frameworks
- LangChain
- LangGraph
- CrewAI
- LlamaIndex
## Vector Databases
- ChromaDB
- FAISS
## AI Models
- GPT
- Llama3
- Embedding Models
## Databases
- PostgreSQL
- SQLite
## Containerization
- Docker
---

# RAG System Components

## RAG Tools

| Tool | Purpose |
|------|----------|
| document_ingestor.py | Load documents |
| chunking_tool.py | Split content into chunks |
| embedding_tool.py | Generate embeddings |
| vector_store_tool.py | Store vectors |
| semantic_search_tool.py | Retrieve related content |
| rag_retriever_tool.py | Main retrieval pipeline |
| context_builder_tool.py | Build LLM context |

---

# Agentic AI Tools

## Logic Evaluation Tools

| Tool | Purpose |
|------|----------|
| parser_tool.py | Parse boolean expressions |
| truth_table_tool.py | Generate truth tables |
| simplifier_tool.py | Simplify expressions |
| equivalence_tool.py | Check equivalence |
| kmap_solver_tool.py | K-map minimization |
| proof_checker_tool.py | Validate proofs |
| sat_solver_tool.py | SAT solving |
| logic_debugger_tool.py | Detect logical flaws |

---

## Code Evaluation Tools

| Tool | Purpose |
|------|----------|
| code_parser_tool.py | Parse source code |
| syntax_checker_tool.py | Detect syntax errors |
| correctness_tool.py | Run test cases |
| edgecase_tool.py | Generate edge cases |
| complexity_tool.py | Analyze complexity |
| security_tool.py | Detect vulnerabilities |
| plagiarism_detector_tool.py | Similarity detection |
| flowchart_generator_tool.py | Generate flowcharts |
| algorithm_visualizer_tool.py | Visualize algorithms |

---

## Educational AI Tools

| Tool | Purpose |
|------|----------|
| hints_generator_tool.py | Generate hints |
| beginner_explainer_tool.py | Simplify explanations |
| adaptive_difficulty_tool.py | Adjust question difficulty |
| feedback_generator_tool.py | Generate feedback |
| grading_tool.py | AI-based grading |
| learning_gap_detector.py | Identify weak areas |

---

## Faculty Tools

| Tool | Purpose |
|------|----------|
| auto_quiz_generator.py | Generate quizzes |
| batch_grader_tool.py | Grade multiple submissions |
| question_bank_builder.py | Create question banks |
| csv_report_generator.py | Export reports |
| classroom_dashboard_tool.py | Faculty analytics |

---

# MCP Tool Layer

The MCP layer connects all AI tools and enables agent communication.

## Example MCP Registration

```python
@mcp.tool()
def generate_truth_table(expression: str):
    pass

@mcp.tool()
def evaluate_code(language: str, code: str):
    pass

@mcp.tool()
def solve_kmap(truth_table: dict):
    pass
```

---

# Multi-Agent Architecture

| Agent | Responsibility |
|------|----------------|
| Supervisor Agent | Workflow orchestration |
| Logic Agent | Boolean reasoning |
| Code Agent | Code evaluation |
| Security Agent | Vulnerability detection |
| Complexity Agent | Performance analysis |
| Tutor Agent | Educational guidance |
| Feedback Agent | Human-readable feedback |
| RAG Agent | Knowledge retrieval |

---

# Example Workflow

## Boolean Logic Validation

### Input
```text
!(A || B)
```

### Output
```text
Using De Morgan's Law:

!(A || B) = !A && !B

Both A and B must be false.
```

---

## Code Evaluation

### Input
```python
def factorial(n):
    if n == 1:
        return 1
    return n * factorial(n-1)
```

### AI Feedback
```text
Edge case missing for n = 0.

Suggested Fix:
if n == 0:
    return 1
```

---

# Folder Structure

```text
LogicValidator/
│
├── backend/
│   ├── agents/
│   ├── rag/
│   ├── mcp_tools/
│   ├── parser/
│   ├── evaluator/
│   ├── api/
│   └── models/
│
├── frontend/
│   ├── components/
│   ├── pages/
│   └── services/
│
├── vector_db/
├── datasets/
├── prompts/
├── docs/
└── README.md
```

---

# Installation

## Clone Repository

```bash
git clone https://github.com/your-username/LogicValidator.git
cd LogicValidator
```

---

## Backend Setup

```bash
cd backend

python -m venv venv

source venv/bin/activate
```

### Windows

```bash
venv\Scripts\activate
```

Install dependencies:

```bash
pip install -r requirements.txt
```

Run FastAPI server:

```bash
uvicorn main:app --reload
```

---

## Frontend Setup

```bash
cd frontend

npm install

npm run dev
```

---

# Future Enhancements

- Voice-based AI tutor
- Real-time collaborative classroom mode
- Competitive coding evaluator
- Hardware logic circuit integration
- AI-powered placement preparation
- IEEE publication support
- Cloud deployment

---

# Research Areas Covered

- Retrieval-Augmented Generation (RAG)
- Agentic AI
- Multi-Agent Systems
- Educational AI
- Formal Verification
- Static Code Analysis
- Symbolic Reasoning
- Explainable AI (XAI)

---

# Project Outcomes

Students and faculty can:

- Validate logic expressions
- Evaluate student programs
- Generate quizzes automatically
- Analyze learning patterns
- Receive AI-based explanations
- Automate classroom assessment
- Simulate digital logic systems

---

# Contributors

- Full Stack AI Development Team
- Educational AI Research Contributors
- LogicValidator Project

---

# License

MIT License

---

# Acknowledgements

Special thanks to:
- LangChain
- CrewAI
- LangGraph
- ChromaDB
- FastAPI
- React
- OpenAI
```
