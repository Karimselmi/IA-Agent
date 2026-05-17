# 🔐 Expert Agent in Cybersecurity

An autonomous AI agent specialized in **Cybersecurity and Pentesting**, powered by **LLaMA 3.3 70B via Groq**, with a **hybrid RAG pipeline**, **real-time CVE search**, **Python code execution**, and **session memory** — all accessible through an interactive **Gradio** web interface.

Built with the **ReAct paradigm** (Reasoning + Acting), the agent reasons step by step, selects the right tool, observes the result, and iterates until it delivers a complete, sourced answer.

---

## 👥 Team

| Name | Role |
|------|------|
| Karim Selmi | Developer |
| Ayoub Saidi | Developer |
| Neder Jarboui | Developer |

**TEK-UP University — IA Générative — 2025–2026**

---

## 🛠️ Features

- 🌐 **Real-time CVE search** via Tavily API (NVD, Exploit-DB, OWASP sources)
- 📄 **PDF analysis** with hybrid RAG (FAISS semantic + BM25 lexical)
- 🐍 **Python code execution** (encoding, hashing, log parsing)
- 🧠 **Session memory** (save target IPs, scope, found vulnerabilities)
- 🔄 **ReAct multi-step reasoning** (Thought → Action → Observation → Final Answer)
- 🔁 **Automatic API fallback** (switches to backup key on 429 rate limit)
- ⚠️ **Built-in ethical guardrails** (educational use only, authorized systems)

---

## 🗂️ Project Structure

```
expert-agent-cybersecurity/
├── app.py                        ← Gradio UI entry point
├── agent/
│   ├── __init__.py               ← Package marker
│   ├── core.py                   ← ReAct loop + Groq API calls
│   ├── prompts.py                ← Cybersecurity system prompt
│   └── tools/
│       ├── __init__.py           ← Package marker
│       ├── web_search.py         ← Tavily web search (CVE-focused)
│       ├── pdf_rag.py            ← PDF loader + FAISS + BM25 hybrid search
│       ├── code_exec.py          ← Python sandbox with security blocklist
│       └── memory.py             ← Session key-value memory store
├── .env                          ← Secret API keys (never pushed to GitHub)
├── .env.example                  ← Template showing required keys
├── .gitignore                    ← Excludes .env, venv/, FAISS index
├── requirements.txt              ← All Python dependencies
└── README.md                     ← This file
```

---

## ⚙️ Installation

### Prerequisites

- Python 3.11 (download from [python.org](https://python.org) — tick "Add to PATH")
- Git

### Step 1 — Clone the repository

```bash
git clone https://github.com/Karimselmi/IA-Agent.git
cd IA-Agent
```

### Step 2 — Create a virtual environment

**Windows (cmd):**
```cmd
python -m venv venv
venv\Scripts\activate
```

**Linux / macOS:**
```bash
python3 -m venv venv
source venv/bin/activate
```

> You should see `(venv)` appear in your terminal prompt.

### Step 3 — Install dependencies

```bash
pip install -r requirements.txt
```

> First install takes 3–5 minutes (downloads the embedding model ~90MB).

### Step 4 — Configure API keys

Copy the example file and fill in your real keys:

```bash
cp .env.example .env
```

Edit `.env`:

```
GROQ_API_KEY=gsk_your_first_key_here
GROQ_API_KEY_2=gsk_your_second_key_here
TAVILY_API_KEY=tvly_your_key_here
```

**Get your keys:**
- **Groq** (free): [console.groq.com](https://console.groq.com) → API Keys → Create key
- **Tavily** (free, 1000 req/month): [app.tavily.com](https://app.tavily.com) → Dashboard

### Step 5 — Verify your setup

```bash
python test_keys.py
```

Expected output:
```
Groq ✓: Hello
Tavily ✓: [some article title]
```

### Step 6 — Launch the app

```bash
python app.py
```

Open your browser at: **http://127.0.0.1:7860**

---

## 🚀 Usage

### Basic chat
Type any cybersecurity question in the chat box and press **Send**.

### Analyze a PDF
1. Click **"Upload a PDF"** on the right panel
2. Select a pentest report, CVE bulletin, or CTF writeup
3. Click **"Load into agent"**
4. Wait for the ✅ status confirmation
5. Ask questions about the document

### Example questions
```
Cherche les dernières CVE critiques de 2024 pour Apache
Explique comment fonctionne une attaque XSS et donne un payload de test
Écris un script Python pour encoder 'admin:password' en Base64 et MD5
Quelles sont les étapes d'un pentest selon la méthodologie PTES ?
Cherche des writeups CTF sur des challenges de buffer overflow
Explique le Reverse Engineering d'un binaire ELF Linux
```

---

## 🤖 How the ReAct Loop Works

```
User: "Search what SQL injection is, then show a Python detection script"

Thought: I need to first search what SQL injection is
Action: web_search(SQL injection OWASP)
Observation: [real Tavily results with URLs]

Thought: Now I'll write the Python detection script
Action: run_code(python code...)
Observation: [real output of the code]

Final Answer: [complete explanation + sources cited + code output]
```

---

## 🔧 Tools Reference

| Tool | Function | Example call |
|------|----------|--------------|
| `web_search(query)` | Real-time internet search | `web_search(CVE Apache critical 2024)` |
| `analyze_pdf(question)` | Search loaded PDF via RAG | `analyze_pdf(what vulnerabilities were found?)` |
| `run_code(code)` | Execute Python code | `run_code(import base64; print(base64.b64encode(b'admin')))` |
| `save_to_memory(key=value)` | Save session info | `save_to_memory(target=192.168.1.1)` |
| `retrieve_from_memory(key)` | Recall saved info | `retrieve_from_memory(target)` |

---

## 🧠 Models Used

| Model | Purpose | Daily Limit |
|-------|---------|-------------|
| `llama-3.3-70b-versatile` | Primary (best reasoning) | 100K tokens |
| `llama-3.1-8b-instant` | Fallback (auto-switch on 429) | 500K tokens |

The agent automatically switches to the backup key and smaller model when the daily limit is reached — no manual action required.

---

## 📦 Dependencies

```
openai
groq
langchain
langchain-community
langchain-huggingface
langchain-text-splitters
faiss-cpu
gradio
tavily-python
sentence-transformers
pypdf
tiktoken
rank-bm25
python-dotenv
```

Install all at once:
```bash
pip install -r requirements.txt
```

---

## ⚠️ Ethical & Legal Notice

This agent is developed **strictly for educational and academic purposes**.

- All offensive techniques demonstrated must only be applied to **systems you own or have explicit written permission to test**
- The agent includes automatic ethical reminders on offensive topics
- The code executor blocks dangerous system calls (`os.system`, `subprocess`, etc.)
- Never use this tool for unauthorized access to systems

---

## 🐛 Troubleshooting

| Error | Cause | Fix |
|-------|-------|-----|
| `venv\Scripts\activate` fails | PowerShell execution policy | Use `cmd` instead of PowerShell |
| `ModuleNotFoundError` | Package not installed | Run `pip install -r requirements.txt` with venv active |
| `429 Rate limit` | Groq daily quota exceeded | Agent auto-switches to backup key; wait if both exceeded |
| Empty agent response | Groq API key invalid | Check your `.env` file, run `python test_keys.py` |
| PDF not loading | File path issue | Use the upload button in the UI, not a file path |
| Port 7860 in use | Another app running on port | Add `demo.launch(server_port=7861)` in `app.py` |

---

## 📄 License

This project is developed for academic purposes at TEK-UP University.  
For educational use only — 2025–2026.
