import React, { useState, useRef, useEffect } from 'react';
import { 
  MessageSquare, 
  Binary, 
  Code, 
  Terminal, 
  CheckCircle, 
  XCircle, 
  Play, 
  RefreshCw, 
  Search, 
  Cpu, 
  ShieldAlert, 
  FileText, 
  Zap, 
  Copy,
  Info
} from 'lucide-react';

const API_BASE = 'http://localhost:8000/api';

export default function App() {
  const [activeTab, setActiveTab] = useState('chat'); // chat, boolean, code

  return (
    <div className="min-h-screen flex text-gray-100" style={{ backgroundColor: 'hsl(var(--bg-main))' }}>
      {/* Sidebar Navigation */}
      <aside className="w-64 glass-panel m-4 mr-2 flex flex-col justify-between p-6">
        <div>
          {/* Logo */}
          <div className="flex items-center gap-3 mb-8">
            <div className="w-10 h-10 rounded-xl flex items-center justify-center" style={{ background: 'linear-gradient(135deg, #3b82f6 0%, #8b5cf6 100%)' }}>
              <Cpu size={22} className="text-white" />
            </div>
            <div>
              <h1 className="font-bold text-lg tracking-wider leading-none">AGENTIC CS</h1>
              <span className="text-xs text-purple-400 font-medium">CAPSTONE SYSTEM</span>
            </div>
          </div>

          {/* Navigation Links */}
          <nav className="flex flex-col gap-2">
            <button 
              onClick={() => setActiveTab('chat')}
              className={`flex items-center gap-3 px-4 py-3 rounded-xl font-medium transition-all ${activeTab === 'chat' ? 'bg-indigo-600/30 border border-indigo-500/30 text-indigo-400' : 'text-gray-400 hover:bg-gray-800/40 hover:text-gray-200'}`}
            >
              <MessageSquare size={18} />
              AI Orchestrator
            </button>
            <button 
              onClick={() => setActiveTab('boolean')}
              className={`flex items-center gap-3 px-4 py-3 rounded-xl font-medium transition-all ${activeTab === 'boolean' ? 'bg-indigo-600/30 border border-indigo-500/30 text-indigo-400' : 'text-gray-400 hover:bg-gray-800/40 hover:text-gray-200'}`}
            >
              <Binary size={18} />
              Boolean Logic Studio
            </button>
            <button 
              onClick={() => setActiveTab('code')}
              className={`flex items-center gap-3 px-4 py-3 rounded-xl font-medium transition-all ${activeTab === 'code' ? 'bg-indigo-600/30 border border-indigo-500/30 text-indigo-400' : 'text-gray-400 hover:bg-gray-800/40 hover:text-gray-200'}`}
            >
              <Code size={18} />
              Code Analyzer
            </button>
          </nav>
        </div>

        {/* System Info */}
        <div className="border-t border-gray-800/60 pt-4 flex flex-col gap-1 text-xs text-gray-500">
          <div className="flex justify-between">
            <span>Model:</span>
            <span className="text-gray-300 font-mono">llama3.2</span>
          </div>
          <div className="flex justify-between">
            <span>RAG Embed:</span>
            <span className="text-gray-300 font-mono">nomic-embed</span>
          </div>
          <div className="flex justify-between">
            <span>Backend:</span>
            <span className="text-green-500 flex items-center gap-1">● Online</span>
          </div>
        </div>
      </aside>

      {/* Main Content Area */}
      <main className="flex-1 flex flex-col m-4 ml-2 overflow-hidden">
        {activeTab === 'chat' && <ChatView />}
        {activeTab === 'boolean' && <BooleanView />}
        {activeTab === 'code' && <CodeView />}
      </main>
    </div>
  );
}

// -------------------------------------------------------------
// 1. CHAT VIEW (AI ORCHESTRATOR)
// -------------------------------------------------------------
function ChatView() {
  const [messages, setMessages] = useState([
    { role: 'assistant', content: 'Hello! I am your context-aware CS Assistant. Ask me to simplify logic expressions, build truth tables, analyze code complexity, find bugs, or audit security leaks. I will plan and execute RAG search operations and trigger specialized sub-agents to help you.', type: 'chat_response', plan: 'Initial greetings.' }
  ]);
  const [input, setInput] = useState('');
  const [loading, setLoading] = useState(false);
  const chatEndRef = useRef(null);

  useEffect(() => {
    chatEndRef.current?.scrollIntoView({ behavior: 'smooth' });
  }, [messages, loading]);

  const handleSend = async (e) => {
    e.preventDefault();
    if (!input.trim()) return;

    const userMessage = input.trim();
    setInput('');
    setMessages(prev => [...prev, { role: 'user', content: userMessage }]);
    setLoading(true);

    try {
      const response = await fetch(`${API_BASE}/orchestrate`, {
        method: 'POST',
        headers: { 'Content-Type': 'application/json' },
        body: JSON.stringify({ message: userMessage })
      });
      if (!response.ok) throw new Error('API server returned error');
      const data = await response.json();
      
      setMessages(prev => [...prev, {
        role: 'assistant',
        content: data.type === 'tool_result' ? JSON.stringify(data.result) : data.answer,
        type: data.type,
        plan: data.plan,
        tool: data.tool,
        domain: data.domain,
        context: data.context
      }]);
    } catch (err) {
      setMessages(prev => [...prev, { role: 'assistant', content: `Error communicating with server: ${err.message}. Make sure server.py is running on port 8000.`, type: 'error', plan: 'Connection failed.' }]);
    } finally {
      setLoading(false);
    }
  };

  return (
    <div className="flex-1 flex flex-col glass-panel p-6 h-full overflow-hidden">
      {/* Header */}
      <div className="border-b border-gray-800/60 pb-4 mb-4 flex items-center gap-3">
        <MessageSquare className="text-indigo-400" />
        <div>
          <h2 className="font-bold text-lg">AI Master Orchestrator</h2>
          <p className="text-xs text-gray-400">Context-Aware Planner Agent (integrates RAG + sub-agents)</p>
        </div>
      </div>

      {/* Messages Stream */}
      <div className="flex-1 overflow-y-auto pr-2 space-y-4 mb-4" style={{ maxHeight: 'calc(100vh - 200px)' }}>
        {messages.map((msg, i) => (
          <div key={i} className={`flex flex-col ${msg.role === 'user' ? 'items-end' : 'items-start'} animate-fade-in`}>
            {/* Planner Trace Subtitle */}
            {msg.role === 'assistant' && msg.plan && (
              <span className="text-[10px] text-indigo-400/80 font-mono mb-1 ml-4 flex items-center gap-1">
                <Zap size={10} />
                Plan: {msg.plan}
              </span>
            )}
            
            <div className={`max-w-2xl px-4 py-3 rounded-2xl border ${msg.role === 'user' ? 'bg-indigo-600/10 border-indigo-500/20 text-gray-100 rounded-tr-none' : 'bg-gray-900/60 border-gray-800/80 text-gray-200 rounded-tl-none'}`}>
              {msg.type === 'tool_result' ? (
                <RenderToolResult domain={msg.domain} tool={msg.tool} data={JSON.parse(msg.content)} />
              ) : (
                <div className="text-sm whitespace-pre-wrap leading-relaxed">{msg.content}</div>
              )}
            </div>

            {/* RAG Context Expandable Drawer */}
            {msg.role === 'assistant' && msg.context && (
              <details className="mt-2 ml-4 max-w-xl">
                <summary className="text-xs text-gray-500 hover:text-gray-300 cursor-pointer flex items-center gap-1 select-none">
                  <Search size={10} />
                  View Retrieved RAG Context
                </summary>
                <pre className="text-[11px] bg-gray-950/60 border border-gray-900 p-3 rounded-xl mt-1 text-gray-400 overflow-x-auto max-h-48 whitespace-pre-wrap leading-normal font-mono">{msg.context}</pre>
              </details>
            )}
          </div>
        ))}

        {loading && (
          <div className="flex flex-col items-start animate-fade-in">
            <span className="text-[10px] text-indigo-400/80 font-mono mb-1 ml-4 flex items-center gap-1">
              <RefreshCw size={10} className="animate-spin" />
              Planner: Designing execution path...
            </span>
            <div className="bg-gray-900/60 border border-gray-800/80 px-4 py-3 rounded-2xl rounded-tl-none">
              <div className="flex items-center min-h-[20px]">
                <div className="typing-dot"></div>
                <div className="typing-dot"></div>
                <div className="typing-dot"></div>
              </div>
            </div>
          </div>
        )}
        <div ref={chatEndRef} />
      </div>

      {/* Input bar */}
      <form onSubmit={handleSend} className="flex gap-2 border-t border-gray-800/60 pt-4">
        <input 
          type="text" 
          value={input}
          onChange={(e) => setInput(e.target.value)}
          placeholder="Ask a question or request a logical operation..." 
          className="flex-1 form-input text-sm"
          disabled={loading}
        />
        <button type="submit" className="btn-primary flex items-center gap-2 px-5 py-3 text-sm" disabled={loading}>
          <Play size={14} />
          Send
        </button>
      </form>
    </div>
  );
}

// Helper component to render agent tool results inside chat bubbles
function RenderToolResult({ domain, tool, data }) {
  if (domain === 'boolean') {
    if (tool === 'simplify') {
      return (
        <div className="text-sm space-y-2">
          <p className="font-semibold text-green-400">Simplification Complete:</p>
          <div className="bg-black/30 p-2 rounded border border-gray-800 font-mono">
            <span className="text-gray-500">Original:</span> {data.original_expression}<br/>
            <span className="text-green-400 font-bold">Simplified:</span> {data.simplified_expression}
          </div>
          {data.steps && data.steps.length > 0 && (
            <div className="text-xs space-y-1">
              <span className="text-gray-400 font-medium">Steps:</span>
              {data.steps.map((s, idx) => (
                <div key={idx} className="pl-2 border-l border-indigo-500/30">
                  <span className="text-indigo-400">Step {s.step_num}:</span> {s.expression} <span className="text-purple-400 font-medium">({s.law_applied})</span>
                  <p className="text-[11px] text-gray-500">{s.description}</p>
                </div>
              ))}
            </div>
          )}
        </div>
      );
    }
    if (tool === 'sat') {
      return (
        <div className="text-sm space-y-2">
          <div className="flex items-center gap-2">
            <span className="font-semibold">SAT Solver:</span>
            <span className={`px-2 py-0.5 rounded text-xs font-bold ${data.is_satisfiable ? 'bg-green-500/20 text-green-400 border border-green-500/20' : 'bg-red-500/20 text-red-400 border border-red-500/20'}`}>
              {data.is_satisfiable ? 'SATISFIABLE' : 'UNSATISFIABLE'}
            </span>
          </div>
          {data.is_satisfiable && data.satisfying_assignment && (
            <div className="bg-black/30 p-2 rounded border border-gray-800 text-xs space-y-1">
              <span className="text-gray-400 font-medium">Satisfying Assignment:</span>
              <pre className="font-mono text-green-400 mt-1">{JSON.stringify(data.satisfying_assignment, null, 2)}</pre>
            </div>
          )}
          {data.dpll_steps && (
            <div className="text-[11px] text-gray-500 max-h-24 overflow-y-auto">
              <p className="font-semibold text-gray-400">DPLL Log:</p>
              {data.dpll_steps.map((step, idx) => <p key={idx}>- {step}</p>)}
            </div>
          )}
        </div>
      );
    }
    if (tool === 'truth_table' || tool === 'truth-table') {
      return <RenderTruthTableResult data={data} />;
    }
    if (tool === 'equivalence') {
      return <RenderEquivalenceResult data={data} />;
    }
    if (tool === 'cnf_dnf' || tool === 'cnf-dnf') {
      return <RenderCnfDnfResult data={data} />;
    }
    if (tool === 'kmap') {
      return <RenderKmapResult data={data} />;
    }
  }

  if (domain === 'code') {
    if (tool === 'complexity') {
      return (
        <div className="text-sm space-y-2">
          <p className="font-semibold text-indigo-400">Algorithmic Complexity Report:</p>
          <div className="grid grid-cols-2 gap-2">
            <div className="bg-black/30 p-2 rounded border border-gray-800">
              <span className="text-[10px] text-gray-500 uppercase tracking-wider block">Time Complexity</span>
              <span className="font-mono text-indigo-400 font-bold text-base">{data.time_complexity}</span>
            </div>
            <div className="bg-black/30 p-2 rounded border border-gray-800">
              <span className="text-[10px] text-gray-500 uppercase tracking-wider block">Space Complexity</span>
              <span className="font-mono text-indigo-400 font-bold text-base">{data.space_complexity}</span>
            </div>
          </div>
          <p className="text-xs text-gray-400 mt-1 leading-normal">{data.explanation}</p>
        </div>
      );
    }
    if (tool === 'logic_bug') {
      return (
        <div className="text-sm space-y-2">
          <p className="font-semibold text-red-400">Logic Bugs Diagnostic:</p>
          {data.has_bugs && data.bugs && data.bugs.length > 0 ? (
            <div className="space-y-2">
              {data.bugs.map((b, idx) => (
                <div key={idx} className="bg-red-950/20 border border-red-500/20 p-3 rounded-xl text-xs">
                  <div className="flex justify-between items-center mb-1">
                    <span className="font-bold text-red-400">{b.category}</span>
                    <span className="text-[10px] bg-red-500/20 text-red-400 px-1.5 py-0.5 rounded font-bold uppercase">{b.severity}</span>
                  </div>
                  <p className="text-gray-300">{b.description}</p>
                  <p className="text-gray-400 mt-1"><span className="text-gray-500">Fix:</span> {b.fix}</p>
                </div>
              ))}
            </div>
          ) : (
            <div className="bg-green-500/10 border border-green-500/20 p-2 rounded text-green-400 text-xs flex items-center gap-2">
              <CheckCircle size={14} /> No logic bugs detected.
            </div>
          )}
        </div>
      );
    }
  }

  // Fallback representation
  return (
    <div className="text-sm font-mono whitespace-pre-wrap max-h-60 overflow-auto">
      {JSON.stringify(data, null, 2)}
    </div>
  );
}

// -------------------------------------------------------------
// 2. BOOLEAN logic STUDIO VIEW
// -------------------------------------------------------------
function BooleanView() {
  const [expr, setExpr] = useState('(A AND B) OR (A AND NOT B)');
  const [expr2, setExpr2] = useState('A');
  const [activeTool, setActiveTool] = useState('simplify');
  const [loading, setLoading] = useState(false);
  const [result, setResult] = useState(null);
  const [error, setError] = useState(null);

  const handleExecute = async () => {
    setLoading(true);
    setResult(null);
    setError(null);
    try {
      const endpoint = `${API_BASE}/boolean/${activeTool === 'truth-table' ? 'truth-table' : activeTool}`;
      const payload = activeTool === 'equivalence' ? { expr1: expr, expr2: expr2 } : { expr: expr };
      
      const response = await fetch(endpoint, {
        method: 'POST',
        headers: { 'Content-Type': 'application/json' },
        body: JSON.stringify(payload)
      });
      if (!response.ok) {
        const errData = await response.json();
        throw new Error(errData.detail || 'Execution error');
      }
      const data = await response.json();
      setResult(data);
    } catch (err) {
      setError(err.message);
    } finally {
      setLoading(false);
    }
  };

  return (
    <div className="flex-1 flex flex-col glass-panel p-6 h-full overflow-hidden">
      {/* Header */}
      <div className="border-b border-gray-800/60 pb-4 mb-6 flex items-center gap-3">
        <Binary className="text-indigo-400" />
        <div>
          <h2 className="font-bold text-lg">Boolean Logic Studio</h2>
          <p className="text-xs text-gray-400">Apply algebraic laws, build truth tables, solve SAT, and minimize maps.</p>
        </div>
      </div>

      <div className="grid grid-cols-3 gap-6 flex-1 overflow-hidden">
        {/* Controls Column */}
        <div className="col-span-1 flex flex-col gap-4">
          <div className="flex flex-col gap-2">
            <label className="text-xs font-semibold text-gray-400">Logic Expression:</label>
            <input 
              type="text" 
              value={expr}
              onChange={(e) => setExpr(e.target.value)}
              className="form-input text-sm font-mono"
              placeholder="e.g. A AND B OR NOT A"
            />
          </div>

          {activeTool === 'equivalence' && (
            <div className="flex flex-col gap-2">
              <label className="text-xs font-semibold text-gray-400">Equivalent Expression:</label>
              <input 
                type="text" 
                value={expr2}
                onChange={(e) => setExpr2(e.target.value)}
                className="form-input text-sm font-mono"
                placeholder="e.g. NOT A OR B"
              />
            </div>
          )}

          {/* Tools grid selection */}
          <div className="flex flex-col gap-2">
            <label className="text-xs font-semibold text-gray-400">Operations:</label>
            <div className="grid grid-cols-2 gap-2">
              {[
                { id: 'parse', label: 'Parse & Precedence' },
                { id: 'truth-table', label: 'Truth Table' },
                { id: 'equivalence', label: 'Equivalence Check' },
                { id: 'simplify', label: 'Algebra Simplify' },
                { id: 'cnf-dnf', label: 'CNF / DNF' },
                { id: 'sat', label: 'SAT Solving' },
                { id: 'kmap', label: 'Karnaugh Map' }
              ].map(t => (
                <button
                  key={t.id}
                  onClick={() => { setActiveTool(t.id); setResult(null); setError(null); }}
                  className={`px-3 py-2 rounded-lg text-xs font-medium border text-left transition-all ${activeTool === t.id ? 'bg-indigo-600/20 border-indigo-500 text-indigo-400' : 'bg-gray-900/40 border-gray-800 text-gray-400 hover:border-gray-700'}`}
                >
                  {t.label}
                </button>
              ))}
            </div>
          </div>

          <button 
            onClick={handleExecute} 
            className="btn-primary w-full flex items-center justify-center gap-2 mt-4"
            disabled={loading}
          >
            {loading ? <RefreshCw className="animate-spin" size={16} /> : <Play size={16} />}
            Execute Sub-Agent
          </button>
        </div>

        {/* Output Panel Column */}
        <div className="col-span-2 glass-panel p-4 flex flex-col overflow-y-auto max-h-[calc(100vh-230px)]">
          <div className="flex items-center gap-2 border-b border-gray-800/60 pb-2 mb-4">
            <Terminal size={14} className="text-gray-500" />
            <span className="text-xs text-gray-500 font-semibold uppercase tracking-wider">Output Terminal</span>
          </div>

          {loading && (
            <div className="flex-1 flex flex-col items-center justify-center text-gray-500 text-sm">
              <RefreshCw className="animate-spin text-indigo-500 mb-2" size={32} />
              <span>Logic Agent solving...</span>
            </div>
          )}

          {error && (
            <div className="bg-red-500/10 border border-red-500/20 p-4 rounded-xl text-red-400 text-sm flex items-center gap-2">
              <XCircle size={18} />
              <span>Execution failed: {error}</span>
            </div>
          )}

          {!loading && !result && !error && (
            <div className="flex-1 flex flex-col items-center justify-center text-gray-500 text-sm">
              <Info size={32} className="mb-2 text-gray-600" />
              <span>Configure inputs and click execute to query the sub-agent.</span>
            </div>
          )}

          {result && (
            <div className="space-y-4 animate-fade-in">
              {activeTool === 'parse' && <RenderParseResult data={result} />}
              {activeTool === 'truth-table' && <RenderTruthTableResult data={result} />}
              {activeTool === 'equivalence' && <RenderEquivalenceResult data={result} />}
              {activeTool === 'simplify' && <RenderSimplifyResult data={result} />}
              {activeTool === 'cnf-dnf' && <RenderCnfDnfResult data={result} />}
              {activeTool === 'sat' && <RenderSatResult data={result} />}
              {activeTool === 'kmap' && <RenderKmapResult data={result} />}
            </div>
          )}
        </div>
      </div>
    </div>
  );
}

// -------------------------------------------------------------
// sub-rendering tools for Boolean logic
// -------------------------------------------------------------
function RenderParseResult({ data }) {
  return (
    <div className="space-y-3">
      <div className="flex items-center gap-2">
        <span className="text-sm font-semibold">Parser Status:</span>
        <span className={`px-2 py-0.5 rounded text-xs font-bold ${data.is_valid ? 'bg-green-500/20 text-green-400 border border-green-500/20' : 'bg-red-500/20 text-red-400 border border-red-500/20'}`}>
          {data.is_valid ? 'VALID' : 'INVALID'}
        </span>
      </div>
      <div className="bg-black/30 p-3 rounded-xl border border-gray-800 font-mono text-xs">
        <p className="text-gray-500 mb-1">Tokens Identified:</p>
        <div className="flex flex-wrap gap-1">
          {data.tokens && data.tokens.map((t, idx) => {
            const displayText = typeof t === 'object' && t !== null ? (t.token || JSON.stringify(t)) : String(t);
            return <span key={idx} className="bg-gray-800 px-1.5 py-0.5 rounded text-gray-300">{displayText}</span>;
          })}
        </div>
      </div>
      {data.operator_precedence_applied && (
        <div className="bg-black/30 p-3 rounded-xl border border-gray-800 text-xs">
          <p className="text-gray-400 font-semibold mb-2">Operator Precedence Tree Resolution:</p>
          <table className="w-full text-left">
            <thead>
              <tr className="border-b border-gray-800 text-gray-500 font-medium">
                <th className="pb-1">Operator</th>
                <th className="pb-1">Rank</th>
              </tr>
            </thead>
            <tbody>
              {data.operator_precedence_applied.map((op, idx) => (
                <tr key={idx} className="border-b border-gray-900/50">
                  <td className="py-1 font-mono text-purple-400">{op.operator}</td>
                  <td className="py-1 text-gray-300">{op.precedence_rank}</td>
                </tr>
              ))}
            </tbody>
          </table>
        </div>
      )}
      {data.parsed_syntax_tree && (
        <div className="bg-black/30 p-3 rounded-xl border border-gray-800 text-xs">
          <p className="text-gray-400 font-semibold mb-2">AST Representation:</p>
          <pre className="font-mono text-indigo-400 whitespace-pre">{data.parsed_syntax_tree}</pre>
        </div>
      )}
    </div>
  );
}

function RenderTruthTableResult({ data }) {
  if (!data) return <p className="text-xs text-gray-500">No truth table data available.</p>;

  // Normalize headers safely
  const headers = Array.isArray(data.headers) ? data.headers : [];

  // Normalize rows safely to always be an array of arrays
  let rows = [];
  if (Array.isArray(data.rows)) {
    rows = data.rows.map(row => {
      if (Array.isArray(row)) return row;
      if (row && typeof row === 'object') {
        // If it's an object, map it to headers if possible
        if (headers.length > 0) {
          return headers.map(h => row[h]);
        }
        return Object.values(row);
      }
      return [row];
    });
  }

  return (
    <div className="space-y-3">
      <p className="text-sm font-semibold">Generated Truth Table:</p>
      {rows.length > 0 ? (
        <div className="overflow-x-auto border border-gray-800 rounded-xl">
          <table className="w-full text-left font-mono text-xs">
            <thead>
              <tr className="bg-gray-900/80 border-b border-gray-800 text-gray-400">
                {headers.map((h, i) => <th key={i} className="p-3 font-semibold">{h}</th>)}
              </tr>
            </thead>
            <tbody>
              {rows.map((row, r_idx) => (
                <tr key={r_idx} className="border-b border-gray-900/50 hover:bg-gray-800/10">
                  {row.map((cell, c_idx) => {
                    const isOutputCol = c_idx === row.length - 1;
                    const isTrue = cell === true || cell === 1 || String(cell).toLowerCase() === 'true' || String(cell) === '1';
                    return (
                      <td key={c_idx} className={`p-3 font-medium ${isTrue ? 'text-green-400' : 'text-red-400'} ${isOutputCol ? 'bg-indigo-600/5 font-bold border-l border-indigo-950/20' : ''}`}>
                        {cell !== undefined && cell !== null ? String(cell).toUpperCase() : ''}
                      </td>
                    );
                  })}
                </tr>
              ))}
            </tbody>
          </table>
        </div>
      ) : (
        <p className="text-xs text-gray-500 font-mono bg-black/30 p-3 rounded-xl border border-gray-800">
          No row entries found.
        </p>
      )}
      <div className="text-xs text-gray-400 flex justify-between items-center px-1">
        <span>Number of satisfying states: <strong className="text-green-400">{data.satisfying_count !== undefined ? data.satisfying_count : 0}</strong></span>
        {data.dpll_context && <span className="text-[10px] font-mono bg-indigo-500/15 border border-indigo-500/20 px-2 py-0.5 rounded text-indigo-400">{data.dpll_context}</span>}
      </div>
    </div>
  );
}

function RenderEquivalenceResult({ data }) {
  return (
    <div className="space-y-4">
      <div className="flex items-center gap-3">
        <span className="text-sm font-semibold">Status:</span>
        <span className={`px-3 py-1 rounded-xl text-xs font-bold flex items-center gap-1.5 ${data.is_equivalent ? 'bg-green-500/20 text-green-400 border border-green-500/20' : 'bg-red-500/20 text-red-400 border border-red-500/20'}`}>
          {data.is_equivalent ? <CheckCircle size={14} /> : <XCircle size={14} />}
          {data.is_equivalent ? 'LOGICALLY EQUIVALENT' : 'NOT EQUIVALENT'}
        </span>
      </div>

      <div className="bg-black/30 p-3 rounded-xl border border-gray-800 text-xs font-mono">
        <span className="text-gray-500">Exp 1:</span> {data.expression_1}<br/>
        <span className="text-gray-500">Exp 2:</span> {data.expression_2}
      </div>

      {data.step_by_step_proof && (
        <div className="space-y-2">
          <p className="text-xs font-semibold text-gray-400">Proof Steps ({data.proof_method}):</p>
          <div className="bg-black/30 p-3 rounded-xl border border-gray-800 space-y-1 text-xs">
            {data.step_by_step_proof.map((step, idx) => <p key={idx} className="text-gray-300 font-mono">- {step}</p>)}
          </div>
        </div>
      )}

      {!data.is_equivalent && data.counterexample && (
        <div className="bg-red-500/10 border border-red-500/20 p-3 rounded-xl text-xs space-y-1">
          <p className="font-bold text-red-400">Counterexample assignment:</p>
          <pre className="font-mono text-red-400 mt-1">{JSON.stringify(data.counterexample, null, 2)}</pre>
        </div>
      )}
    </div>
  );
}

function RenderSimplifyResult({ data }) {
  return (
    <div className="space-y-4">
      <div className="grid grid-cols-2 gap-3 font-mono text-xs">
        <div className="bg-black/30 p-3 rounded-xl border border-gray-800">
          <span className="text-[10px] text-gray-500 uppercase tracking-wider block mb-1">Original expression</span>
          <span className="text-gray-300 font-semibold">{data.original_expression}</span>
        </div>
        <div className="bg-green-500/5 p-3 rounded-xl border border-green-500/20">
          <span className="text-[10px] text-green-500/80 uppercase tracking-wider block mb-1">Simplified expression</span>
          <span className="text-green-400 font-bold text-sm">{data.simplified_expression}</span>
        </div>
      </div>

      {data.steps && (
        <div className="space-y-2">
          <p className="text-xs font-semibold text-gray-400">Algebraic Transformation Steps:</p>
          <div className="space-y-2">
            {data.steps.map((s, idx) => (
              <div key={idx} className="bg-black/30 border border-gray-850 p-3 rounded-xl text-xs">
                <div className="flex justify-between items-center mb-1 font-mono">
                  <span className="text-indigo-400 font-bold">Step {s.step_num}</span>
                  <span className="text-purple-400 font-medium">[{s.law_applied}]</span>
                </div>
                <p className="font-mono text-gray-300 my-1">{s.expression}</p>
                <p className="text-[11px] text-gray-500 mt-1">{s.description}</p>
              </div>
            ))}
          </div>
        </div>
      )}
    </div>
  );
}

function RenderCnfDnfResult({ data }) {
  return (
    <div className="space-y-4">
      <div className="bg-black/30 p-3 rounded-xl border border-gray-850 font-mono text-xs">
        <span className="text-gray-500">Expression:</span> {data.original_expression}
      </div>

      <div className="space-y-2 font-mono text-xs">
        <div className="bg-indigo-500/5 p-3 rounded-xl border border-indigo-500/20">
          <span className="text-[10px] text-indigo-400 uppercase tracking-wider block mb-1">Conjunctive Normal Form (CNF)</span>
          <span className="text-gray-300 font-medium">{data.cnf}</span>
        </div>
        <div className="bg-purple-500/5 p-3 rounded-xl border border-purple-500/20">
          <span className="text-[10px] text-purple-400 uppercase tracking-wider block mb-1">Disjunctive Normal Form (DNF)</span>
          <span className="text-gray-300 font-medium">{data.dnf}</span>
        </div>
      </div>

      <div className="grid grid-cols-2 gap-4 text-xs">
        {data.steps_cnf && (
          <div className="space-y-2">
            <p className="font-semibold text-gray-400">CNF Derivation Steps:</p>
            <div className="bg-black/30 p-3 rounded-xl border border-gray-850 space-y-1 font-mono">
              {data.steps_cnf.map((step, idx) => <p key={idx} className="text-gray-400">- {step}</p>)}
            </div>
          </div>
        )}
        {data.steps_dnf && (
          <div className="space-y-2">
            <p className="font-semibold text-gray-400">DNF Derivation Steps:</p>
            <div className="bg-black/30 p-3 rounded-xl border border-gray-850 space-y-1 font-mono">
              {data.steps_dnf.map((step, idx) => <p key={idx} className="text-gray-400">- {step}</p>)}
            </div>
          </div>
        )}
      </div>
    </div>
  );
}

function RenderSatResult({ data }) {
  return (
    <div className="space-y-4">
      <div className="flex items-center gap-3">
        <span className="text-sm font-semibold">SAT Verdict:</span>
        <span className={`px-3 py-1 rounded-xl text-xs font-bold ${data.is_satisfiable ? 'bg-green-500/20 text-green-400 border border-green-500/20' : 'bg-red-500/20 text-red-400 border border-red-500/20'}`}>
          {data.is_satisfiable ? 'SATISFIABLE' : 'UNSATISFIABLE'}
        </span>
      </div>

      {data.is_satisfiable && data.satisfying_assignment && (
        <div className="bg-black/30 p-3 rounded-xl border border-gray-850 text-xs">
          <p className="font-bold text-green-400 mb-2">Satisfying Variable Assignment:</p>
          <div className="grid grid-cols-3 gap-2 font-mono">
            {Object.entries(data.satisfying_assignment).map(([k, v]) => (
              <div key={k} className="bg-gray-900/50 p-2 rounded border border-gray-800 flex justify-between items-center">
                <span className="text-indigo-400 font-bold">{k}</span>
                <span className={v ? 'text-green-400' : 'text-red-400'}>{String(v).toUpperCase()}</span>
              </div>
            ))}
          </div>
        </div>
      )}

      {data.dpll_steps && (
        <div className="space-y-2">
          <p className="text-xs font-semibold text-gray-400">DPLL Algorithm Steps:</p>
          <div className="bg-black/30 p-3 rounded-xl border border-gray-850 space-y-1 font-mono text-xs max-h-48 overflow-y-auto">
            {data.dpll_steps.map((step, idx) => <p key={idx} className="text-gray-400">- {step}</p>)}
          </div>
        </div>
      )}

      {data.learned_clauses && data.learned_clauses.length > 0 && (
        <div className="bg-black/30 p-3 rounded-xl border border-gray-850 text-xs font-mono">
          <p className="font-semibold text-purple-400 mb-1">CDCL Conflict-Learned Clauses:</p>
          <div className="flex flex-wrap gap-1">
            {data.learned_clauses.map((c, idx) => <span key={idx} className="bg-purple-950/20 border border-purple-500/20 px-2 py-0.5 rounded text-purple-400">{c}</span>)}
          </div>
        </div>
      )}
    </div>
  );
}

function RenderKmapResult({ data }) {
  return (
    <div className="space-y-4">
      <div className="grid grid-cols-2 gap-4">
        {data.kmap_grid_layout && (
          <div className="space-y-2">
            <p className="text-xs font-semibold text-gray-400 font-mono">Karnaugh Map Grid Layout:</p>
            <pre className="font-mono bg-black/30 p-3 border border-gray-850 rounded-xl text-xs text-indigo-400 leading-normal">{data.kmap_grid_layout}</pre>
          </div>
        )}

        <div className="space-y-3 text-xs">
          {data.prime_implicants && (
            <div className="bg-black/30 p-3 border border-gray-850 rounded-xl">
              <span className="text-[10px] text-gray-500 uppercase tracking-wider block mb-1">Prime Implicants (PI)</span>
              <div className="flex flex-wrap gap-1 font-mono">
                {data.prime_implicants.map((pi, idx) => <span key={idx} className="bg-gray-800 px-2 py-0.5 rounded text-gray-300">{pi}</span>)}
              </div>
            </div>
          )}

          {data.essential_prime_implicants && (
            <div className="bg-black/30 p-3 border border-gray-850 rounded-xl">
              <span className="text-[10px] text-gray-500 uppercase tracking-wider block mb-1">Essential Prime Implicants (EPI)</span>
              <div className="flex flex-wrap gap-1 font-mono">
                {data.essential_prime_implicants.map((epi, idx) => <span key={idx} className="bg-indigo-950/20 border border-indigo-500/20 px-2 py-0.5 rounded text-indigo-400">{epi}</span>)}
              </div>
            </div>
          )}
        </div>
      </div>

      <div className="bg-green-500/5 p-3 border border-green-500/20 rounded-xl font-mono text-xs">
        <span className="text-[10px] text-green-500/80 uppercase tracking-wider block mb-1">Minimized Boolean Expression</span>
        <span className="text-green-400 font-bold text-sm">{data.minimized_expression}</span>
      </div>

      {data.grouping_logic && (
        <div className="text-xs bg-black/30 p-3 border border-gray-850 rounded-xl text-gray-400 leading-relaxed">
          <p className="font-semibold text-gray-300 mb-1">Adjacency Grouping Logic:</p>
          {data.grouping_logic}
        </div>
      )}
    </div>
  );
}

// -------------------------------------------------------------
// 3. CODE EVALUATION ANALYZER VIEW
// -------------------------------------------------------------
function CodeView() {
  const [code, setCode] = useState(
    "def bubble_sort(arr):\n" +
    "    n = len(arr)\n" +
    "    for i in range(n):\n" +
    "        for j in range(0, n-i-1):\n" +
    "            if arr[j] > arr[j+1]:\n" +
    "                arr[j], arr[j+1] = arr[j+1], arr[j]\n" +
    "    return arr"
  );
  const [code2, setCode2] = useState('');
  const [spec, setSpec] = useState('Verify the function sorts array in-place and terminates.');
  const [lang, setLang] = useState('Python');
  const [activeTool, setActiveTool] = useState('complexity');
  const [loading, setLoading] = useState(false);
  const [result, setResult] = useState(null);
  const [error, setError] = useState(null);

  const handleExecute = async () => {
    setLoading(true);
    setResult(null);
    setError(null);
    try {
      const endpoint = `${API_BASE}/code/${activeTool === 'logic-bug' ? 'logic-bug' : activeTool}`;
      let payload = { code: code, language: lang };
      if (activeTool === 'plagiarism') {
        payload = { code1: code, code2: code2 };
      } else if (activeTool === 'verify') {
        payload = { code: code, spec: spec };
      }
      
      const response = await fetch(endpoint, {
        method: 'POST',
        headers: { 'Content-Type': 'application/json' },
        body: JSON.stringify(payload)
      });
      if (!response.ok) {
        const errData = await response.json();
        throw new Error(errData.detail || 'Execution error');
      }
      const data = await response.json();
      setResult(data);
    } catch (err) {
      setError(err.message);
    } finally {
      setLoading(false);
    }
  };

  return (
    <div className="flex-1 flex flex-col glass-panel p-6 h-full overflow-hidden">
      {/* Header */}
      <div className="border-b border-gray-800/60 pb-4 mb-6 flex items-center gap-3">
        <Code className="text-indigo-400" />
        <div>
          <h2 className="font-bold text-lg">Code Evaluation Studio</h2>
          <p className="text-xs text-gray-400">Scan code syntax, find logic bugs, audit security, and measure complexities.</p>
        </div>
      </div>

      <div className="grid grid-cols-2 gap-6 flex-1 overflow-hidden">
        {/* Input area */}
        <div className="flex flex-col gap-4 overflow-y-auto max-h-[calc(100vh-230px)]">
          <div className="flex justify-between items-center">
            <span className="text-xs font-semibold text-gray-400">Code Snippet Input:</span>
            <select 
              value={lang} 
              onChange={(e) => setLang(e.target.value)}
              className="bg-gray-900 border border-gray-800 rounded px-2 py-1 text-xs text-indigo-400 outline-none"
            >
              {['Python', 'Java', 'C', 'JavaScript', 'TypeScript', 'Go', 'Rust'].map(l => (
                <option key={l} value={l}>{l}</option>
              ))}
            </select>
          </div>

          <textarea 
            value={code}
            onChange={(e) => setCode(e.target.value)}
            rows={12}
            className="w-full form-input font-mono text-xs leading-normal p-4 bg-gray-950/60"
            style={{ minHeight: '240px' }}
          />

          {activeTool === 'plagiarism' && (
            <div className="flex flex-col gap-2">
              <label className="text-xs font-semibold text-gray-400">Compare Snippet (Code 2):</label>
              <textarea 
                value={code2}
                onChange={(e) => setCode2(e.target.value)}
                rows={10}
                className="w-full form-input font-mono text-xs leading-normal p-4 bg-gray-950/60"
                placeholder="Paste the second code snippet here to run structural/lexical copy checking..."
              />
            </div>
          )}

          {activeTool === 'verify' && (
            <div className="flex flex-col gap-2">
              <label className="text-xs font-semibold text-gray-400">Verification Specification:</label>
              <input 
                type="text" 
                value={spec}
                onChange={(e) => setSpec(e.target.value)}
                className="form-input text-xs"
                placeholder="e.g. Prove that result equals factorial of n."
              />
            </div>
          )}
        </div>

        {/* Results area */}
        <div className="flex flex-col overflow-hidden h-full">
          {/* Operation selection tabs */}
          <div className="flex border-b border-gray-850 mb-4 overflow-x-auto whitespace-nowrap scrollbar-hide py-1">
            {[
              { id: 'complexity', label: 'Complexity' },
              { id: 'logic-bug', label: 'Logic Bugs' },
              { id: 'security', label: 'Security' },
              { id: 'syntax', label: 'Syntax' },
              { id: 'edge-cases', label: 'Edge Cases' },
              { id: 'style', label: 'Style Check' },
              { id: 'plagiarism', label: 'Plagiarism' },
              { id: 'verify', label: 'Verification' }
            ].map(t => (
              <button
                key={t.id}
                onClick={() => { setActiveTool(t.id); setResult(null); setError(null); }}
                className={`px-3 py-1.5 rounded-lg text-xs font-medium mr-1.5 border transition-all ${activeTool === t.id ? 'bg-indigo-600/20 border-indigo-500 text-indigo-400' : 'bg-transparent border-transparent text-gray-500 hover:text-gray-300'}`}
              >
                {t.label}
              </button>
            ))}
          </div>

          <div className="flex-1 glass-panel p-4 overflow-y-auto max-h-[calc(100vh-280px)]">
            <div className="flex justify-between items-center border-b border-gray-800/60 pb-2 mb-4">
              <span className="text-xs text-gray-500 font-semibold uppercase tracking-wider">Analysis Diagnostic</span>
              <button 
                onClick={handleExecute} 
                className="btn-primary flex items-center gap-1.5 px-3 py-1.5 text-xs"
                disabled={loading}
              >
                {loading ? <RefreshCw className="animate-spin" size={12} /> : <Play size={12} />}
                Run Audit
              </button>
            </div>

            {loading && (
              <div className="h-48 flex flex-col items-center justify-center text-gray-500 text-sm">
                <RefreshCw className="animate-spin text-indigo-500 mb-2" size={32} />
                <span>Sub-agent auditing code...</span>
              </div>
            )}

            {error && (
              <div className="bg-red-500/10 border border-red-500/20 p-4 rounded-xl text-red-400 text-sm flex items-center gap-2">
                <XCircle size={18} />
                <span>Audit failed: {error}</span>
              </div>
            )}

            {!loading && !result && !error && (
              <div className="h-48 flex flex-col items-center justify-center text-gray-500 text-sm">
                <Info size={32} className="mb-2 text-gray-600" />
                <span>Choose a view tab and click Run Audit to query the sub-agent.</span>
              </div>
            )}

            {result && (
              <div className="space-y-4 animate-fade-in">
                {activeTool === 'complexity' && <RenderComplexityResult data={result} />}
                {activeTool === 'logic-bug' && <RenderLogicBugResult data={result} />}
                {activeTool === 'security' && <RenderSecurityResult data={result} />}
                {activeTool === 'syntax' && <RenderSyntaxResult data={result} />}
                {activeTool === 'edge-cases' && <RenderEdgeCasesResult data={result} />}
                {activeTool === 'style' && <RenderStyleResult data={result} />}
                {activeTool === 'plagiarism' && <RenderPlagiarismResult data={result} />}
                {activeTool === 'verify' && <RenderVerifyResult data={result} />}
              </div>
            )}
          </div>
        </div>
      </div>
    </div>
  );
}

// -------------------------------------------------------------
// sub-rendering tools for Code Evaluation
// -------------------------------------------------------------
function RenderComplexityResult({ data }) {
  return (
    <div className="space-y-4">
      <div className="grid grid-cols-2 gap-3 text-xs">
        <div className="bg-black/30 p-3 rounded-xl border border-gray-800">
          <span className="text-[10px] text-gray-500 uppercase tracking-wider block mb-1">Time Complexity</span>
          <span className="font-mono text-indigo-400 font-bold text-base">{data.time_complexity}</span>
        </div>
        <div className="bg-black/30 p-3 rounded-xl border border-gray-800">
          <span className="text-[10px] text-gray-500 uppercase tracking-wider block mb-1">Space Complexity</span>
          <span className="font-mono text-indigo-400 font-bold text-base">{data.space_complexity}</span>
        </div>
      </div>

      <div className="bg-black/30 p-3 rounded-xl border border-gray-800 text-xs leading-relaxed text-gray-300">
        <p className="font-semibold text-gray-200 mb-1">Complexity Analysis Explanation:</p>
        {data.explanation}
      </div>

      <div className="grid grid-cols-2 gap-2 text-xs font-mono">
        <div className="bg-gray-900/50 p-2 rounded border border-gray-850">
          <span className="text-gray-500">Worst Case:</span> {data.worst_case}
        </div>
        <div className="bg-gray-900/50 p-2 rounded border border-gray-850">
          <span className="text-gray-500">Best Case:</span> {data.best_case}
        </div>
      </div>

      {data.optimizations && data.optimizations.length > 0 && (
        <div className="bg-indigo-500/5 border border-indigo-500/20 p-3 rounded-xl text-xs space-y-1">
          <p className="font-bold text-indigo-400">Suggested Optimizations:</p>
          {data.optimizations.map((opt, idx) => <p key={idx} className="text-gray-300">- {opt}</p>)}
        </div>
      )}
    </div>
  );
}

function RenderLogicBugResult({ data }) {
  return (
    <div className="space-y-3 text-xs">
      <div className="flex items-center gap-2">
        <span className="font-semibold text-sm">Logic Audit:</span>
        <span className={`px-2.5 py-0.5 rounded-lg text-xs font-bold ${data.has_bugs ? 'bg-red-500/20 text-red-400 border border-red-500/20' : 'bg-green-500/20 text-green-400 border border-green-500/20'}`}>
          {data.has_bugs ? 'BUGS FOUND' : 'SECURE / NO BUGS'}
        </span>
      </div>

      {data.has_bugs && data.bugs && data.bugs.length > 0 ? (
        <div className="space-y-3">
          {data.bugs.map((bug, idx) => (
            <div key={idx} className="bg-red-950/10 border border-red-500/10 p-3 rounded-xl">
              <div className="flex justify-between items-center mb-1">
                <span className="font-bold text-red-400 text-sm">{bug.category}</span>
                <span className="text-[10px] bg-red-500/20 text-red-400 px-1.5 py-0.5 rounded font-bold uppercase">{bug.severity}</span>
              </div>
              <p className="text-gray-300 my-1">{bug.description}</p>
              <div className="border-t border-gray-900 mt-2 pt-2 flex flex-col gap-1">
                <p className="text-gray-400"><strong className="text-gray-500">Impact:</strong> {bug.impact}</p>
                <p className="text-gray-400"><strong className="text-gray-500">Remediation:</strong> {bug.fix}</p>
              </div>
            </div>
          ))}
        </div>
      ) : (
        <div className="bg-green-500/5 border border-green-500/20 p-4 rounded-xl text-green-400 flex items-center gap-2">
          <CheckCircle size={18} /> No standard logical flaws or runtime crashes identified in scope.
        </div>
      )}
    </div>
  );
}

function RenderSecurityResult({ data }) {
  return (
    <div className="space-y-3 text-xs">
      <div className="flex items-center gap-2">
        <span className="font-semibold text-sm">Security Audit:</span>
        <span className={`px-2.5 py-0.5 rounded-lg text-xs font-bold ${data.vulnerabilities_found ? 'bg-red-500/20 text-red-400 border border-red-500/20' : 'bg-green-500/20 text-green-400 border border-green-500/20'}`}>
          {data.vulnerabilities_found ? 'VULNERABILITY DETECTED' : 'PASSED SECURE'}
        </span>
      </div>

      {data.vulnerabilities_found && data.issues && data.issues.length > 0 ? (
        <div className="space-y-3">
          {data.issues.map((issue, idx) => (
            <div key={idx} className="bg-red-950/15 border border-red-500/20 p-3 rounded-xl">
              <div className="flex justify-between items-center mb-1">
                <span className="font-bold text-red-400">{issue.vulnerability}</span>
                <span className="text-[10px] bg-red-500/20 text-red-400 px-1.5 py-0.5 rounded font-bold uppercase">{issue.risk_level} RISK</span>
              </div>
              <p className="text-[10px] text-purple-400 font-semibold uppercase">{issue.owasp_category}</p>
              <p className="text-gray-300 my-1">{issue.description}</p>
              <p className="text-gray-400 mt-2 pt-2 border-t border-gray-900"><strong className="text-gray-500">Remediation:</strong> {issue.remediation}</p>
            </div>
          ))}
        </div>
      ) : (
        <div className="bg-green-500/5 border border-green-500/20 p-4 rounded-xl text-green-400 flex items-center gap-2">
          <CheckCircle size={18} /> No OWASP vulnerabilities found in code snippet.
        </div>
      )}
    </div>
  );
}

function RenderSyntaxResult({ data }) {
  return (
    <div className="space-y-3 text-xs">
      <div className="flex items-center gap-2">
        <span className="font-semibold text-sm">Compilation/Syntax:</span>
        <span className={`px-2.5 py-0.5 rounded-lg text-xs font-bold ${data.is_valid ? 'bg-green-500/20 text-green-400 border border-green-500/20' : 'bg-red-500/20 text-red-400 border border-red-500/20'}`}>
          {data.is_valid ? 'SYNTAX OK' : 'SYNTAX ERRORS'}
        </span>
      </div>

      {!data.is_valid && data.errors && data.errors.length > 0 ? (
        <div className="space-y-3 font-mono">
          {data.errors.map((err, idx) => (
            <div key={idx} className="bg-black/30 border border-gray-850 p-3 rounded-xl">
              <div className="flex justify-between text-indigo-400 mb-1 text-[11px]">
                <span>Type: {err.error_type}</span>
                <span>Line: {err.line_num} | Col: {err.column}</span>
              </div>
              <p className="text-red-400 my-1">{err.error_message}</p>
              {err.pattern_matched && <p className="text-gray-500 text-[10px]">Pattern: {err.pattern_matched}</p>}
              <p className="text-green-400 mt-2 text-[11px]"><span className="text-gray-500">Suggested Fix:</span> {err.suggested_fix}</p>
            </div>
          ))}
        </div>
      ) : (
        <div className="bg-green-500/5 border border-green-500/20 p-4 rounded-xl text-green-400 flex items-center gap-2">
          <CheckCircle size={18} /> No syntax violations detected for {data.language}.
        </div>
      )}
    </div>
  );
}

function RenderEdgeCasesResult({ data }) {
  return (
    <div className="space-y-4 text-xs">
      {data.equivalence_partitions && (
        <div className="space-y-2">
          <p className="font-semibold text-gray-400">Equivalence Partitions:</p>
          <div className="overflow-x-auto border border-gray-850 rounded-xl">
            <table className="w-full text-left">
              <thead>
                <tr className="bg-gray-900/60 text-gray-500 border-b border-gray-800">
                  <th className="p-2.5">Partition Name</th>
                  <th className="p-2.5">Range / Inputs</th>
                  <th className="p-2.5">Behavior</th>
                </tr>
              </thead>
              <tbody>
                {data.equivalence_partitions.map((part, idx) => (
                  <tr key={idx} className="border-b border-gray-900">
                    <td className="p-2.5 font-bold text-gray-300">{part.partition_name}</td>
                    <td className="p-2.5 font-mono text-purple-400">{part.range}</td>
                    <td className="p-2.5 text-gray-400">{part.expected_behavior}</td>
                  </tr>
                ))}
              </tbody>
            </table>
          </div>
        </div>
      )}

      {data.edge_cases && (
        <div className="space-y-2">
          <p className="font-semibold text-gray-400">Boundary value edge cases to test:</p>
          <div className="space-y-2">
            {data.edge_cases.map((ec, idx) => (
              <div key={idx} className="bg-black/30 border border-gray-850 p-3 rounded-xl font-mono">
                <div className="flex justify-between text-indigo-400 font-bold mb-1 text-[11px]">
                  <span>{ec.case_name}</span>
                  <span>Input: {ec.input_value}</span>
                </div>
                <p className="text-gray-300 text-xs mt-1 font-sans"><span className="text-gray-500 font-sans">Why:</span> {ec.why_it_matters}</p>
                <p className="text-[11px] text-green-400 mt-1"><span className="text-gray-500 font-sans">Expected:</span> {ec.expected_output}</p>
              </div>
            ))}
          </div>
        </div>
      )}
    </div>
  );
}

function RenderStyleResult({ data }) {
  return (
    <div className="space-y-4 text-xs">
      <div className="flex justify-between items-center bg-black/30 p-3 rounded-xl border border-gray-850 font-mono">
        <span className="text-gray-500">Readability Score:</span>
        <span className={`text-base font-bold ${data.score >= 80 ? 'text-green-400' : data.score >= 60 ? 'text-amber-400' : 'text-red-400'}`}>
          {data.score} / 100
        </span>
      </div>

      {data.style_violations && data.style_violations.length > 0 && (
        <div className="space-y-2">
          <p className="font-semibold text-gray-400">Formatting / Style Violations (PEP 8):</p>
          <div className="space-y-2 font-mono">
            {data.style_violations.map((v, idx) => (
              <div key={idx} className="bg-black/30 border border-gray-850 p-3 rounded-xl">
                <div className="flex justify-between text-[11px] mb-1">
                  <span className="text-amber-400 font-bold">{v.rule_violated}</span>
                  <span className="text-gray-500">Line: {v.line_num}</span>
                </div>
                <p className="text-gray-300 text-xs font-sans my-1">{v.description}</p>
                <p className="text-green-400 text-[11px] mt-1"><span className="text-gray-500 font-sans">Fix:</span> {v.fix}</p>
              </div>
            ))}
          </div>
        </div>
      )}

      {data.code_smells && data.code_smells.length > 0 && (
        <div className="space-y-2">
          <p className="font-semibold text-gray-400">Code Smells Identified:</p>
          <div className="space-y-2">
            {data.code_smells.map((smell, idx) => (
              <div key={idx} className="bg-purple-950/10 border border-purple-500/20 p-3 rounded-xl">
                <p className="font-bold text-purple-400 mb-1">{smell.smell_type}</p>
                <p className="text-gray-300 mb-1">{smell.description}</p>
                <p className="text-gray-400 mt-2 pt-2 border-t border-gray-900"><strong className="text-gray-500">Refactoring:</strong> {smell.refactoring_suggestion}</p>
              </div>
            ))}
          </div>
        </div>
      )}
    </div>
  );
}

function RenderPlagiarismResult({ data }) {
  return (
    <div className="space-y-4 text-xs font-mono">
      <div className="flex justify-between items-center bg-black/30 p-3 rounded-xl border border-gray-850">
        <span className="text-gray-500">Overlap Similarity:</span>
        <span className={`text-base font-bold ${data.similarity_score >= 0.7 ? 'text-red-400' : data.similarity_score >= 0.4 ? 'text-amber-400' : 'text-green-400'}`}>
          {(data.similarity_score * 100).toFixed(1)}%
        </span>
      </div>

      <div className="bg-gray-900/50 p-2 rounded border border-gray-850 flex justify-between">
        <span className="text-gray-500">Plagiarism Category:</span>
        <span className="text-indigo-400 font-bold uppercase">{data.plagiarism_type}</span>
      </div>

      {data.identical_code_blocks && data.identical_code_blocks.length > 0 && (
        <div className="space-y-2">
          <p className="font-semibold text-gray-400 font-sans">Overlapping Duplicated Blocks:</p>
          {data.identical_code_blocks.map((block, idx) => (
            <div key={idx} className="bg-black/30 border border-gray-850 p-3 rounded-xl space-y-2">
              <div className="flex justify-between text-[10px] text-gray-500">
                <span>Code 1 Lines: {block.lines_in_1}</span>
                <span>Code 2 Lines: {block.lines_in_2}</span>
              </div>
              <div className="grid grid-cols-2 gap-2 text-[10px]">
                <pre className="p-2 bg-gray-950 rounded text-red-300 overflow-x-auto">{block.code_snippet_1}</pre>
                <pre className="p-2 bg-gray-950 rounded text-red-300 overflow-x-auto">{block.code_snippet_2}</pre>
              </div>
            </div>
          ))}
        </div>
      )}

      {data.indicators && data.indicators.length > 0 && (
        <div className="bg-black/30 p-3 border border-gray-850 rounded-xl space-y-1 font-sans text-gray-400">
          <p className="font-semibold text-gray-300 font-mono text-xs">Copy Indicators Detected:</p>
          {data.indicators.map((ind, idx) => <p key={idx} className="text-xs">- {ind}</p>)}
        </div>
      )}
    </div>
  );
}

function RenderVerifyResult({ data }) {
  return (
    <div className="space-y-4 text-xs font-mono">
      <div className="grid grid-cols-2 gap-3">
        <div className="bg-black/30 p-3 rounded-xl border border-gray-850">
          <span className="text-[10px] text-gray-500 uppercase block mb-1">Precondition</span>
          <span className="text-gray-300 font-bold">{data.precondition}</span>
        </div>
        <div className="bg-black/30 p-3 rounded-xl border border-gray-850">
          <span className="text-[10px] text-gray-500 uppercase block mb-1">Postcondition</span>
          <span className="text-gray-300 font-bold">{data.postcondition}</span>
        </div>
      </div>

      {data.loop_invariants && data.loop_invariants.length > 0 && (
        <div className="bg-purple-950/10 border border-purple-500/20 p-3 rounded-xl">
          <p className="font-semibold text-purple-400 mb-1 font-sans">Loop Invariants Deduced:</p>
          {data.loop_invariants.map((inv, idx) => <p key={idx} className="text-gray-300 font-bold">- {inv}</p>)}
        </div>
      )}

      {data.proof_steps && (
        <div className="space-y-2">
          <p className="font-semibold text-gray-400 font-sans">Hoare Logic Proof Outline Steps:</p>
          <div className="bg-black/30 p-3 border border-gray-850 rounded-xl space-y-1 text-gray-300">
            {data.proof_steps.map((step, idx) => <p key={idx}>- {step}</p>)}
          </div>
        </div>
      )}

      {data.hoare_rules_applied && (
        <div className="bg-black/30 p-3 border border-gray-850 rounded-xl">
          <p className="font-semibold text-indigo-400 mb-1 font-sans">Verification Axioms Applied:</p>
          <div className="flex flex-wrap gap-1">
            {data.hoare_rules_applied.map((rule, idx) => <span key={idx} className="bg-indigo-950/20 border border-indigo-500/20 px-2 py-0.5 rounded text-indigo-400">{rule}</span>)}
          </div>
        </div>
      )}

      <div className="flex justify-between items-center bg-black/30 p-3 rounded-xl border border-gray-850">
        <span className="text-gray-500 font-sans">Formal Solver Status:</span>
        <span className={`px-3 py-1 rounded-xl text-xs font-bold uppercase ${data.verification_status === 'proven' ? 'bg-green-500/20 text-green-400 border border-green-500/20' : 'bg-amber-500/20 text-amber-400 border border-amber-500/20'}`}>
          {data.verification_status}
        </span>
      </div>
    </div>
  );
}
