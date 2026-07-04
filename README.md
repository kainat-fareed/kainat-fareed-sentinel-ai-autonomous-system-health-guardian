# Sentinel AI – Autonomous System Health Guardian

An intelligent multi-agent infrastructure monitoring and data intelligence platform built using **CrewAI**, **LangGraph**, **MCP (Model Context Protocol)**, **RAG**, and **SQLite NL2SQL**.

Sentinel continuously monitors cloud infrastructure, diagnoses system anomalies, recommends safe remediation actions, and enables administrators to query operational telemetry using natural language.

---

# Features

- Multi-Agent AI system using CrewAI
- LangGraph self-healing workflow
- Retrieval-Augmented Generation (RAG) for troubleshooting
- Natural Language to SQL (NL2SQL)
- MCP Server as a unified gateway
- Safety guardrails for high-risk commands
- Infrastructure telemetry analysis
- SQLite operational database
- ChromaDB vector knowledge base

---

# System Architecture
```
                          ┌──────────────────┐
                          │      User        │
                          └────────┬─────────┘
                                   │
                                   ▼
                          ┌──────────────────┐
                          │   Query Router   │
                          └────────┬─────────┘
                 ┌─────────────────┴─────────────────┐
                 ▼                                   ▼
     ┌──────────────────────┐           ┌──────────────────────┐
     │  Database Request    │           │ Incident Request     │
     └────────┬─────────────┘           └────────┬─────────────┘
              ▼                                  ▼
 ┌──────────────────────────┐        ┌──────────────────────────┐
 │ Data Intelligence Agent  │        │ LangGraph Workflow       │
 │ (NL2SQL + Explanation)   │        │ (Monitoring System)      │
 └────────┬─────────────────┘        └────────┬─────────────────┘
          │                                   │
          └──────────────┬────────────────────┘
                         ▼
                ┌──────────────────┐
                │   CrewAI Tools   │
                └────────┬─────────┘
                         ▼
                 ┌──────────────────┐
                 │   MCP Server     │
                 └────────┬─────────┘
      ┌───────────────────┼────────────────────┐
      ▼                   ▼                    ▼
┌────────────┐   ┌──────────────┐   ┌──────────────┐
│ SQLite DB  │   │ RAG (Chroma) │   │ System Logs  │
└────────────┘   └──────────────┘   └──────────────┘
                                    └──────────────┘
                                            ▼
                                   Command Execution
```
---

# Agents

## 1. Monitor Agent

Responsibilities

- Monitor telemetry
- Analyze logs
- Detect anomalies
- Identify affected infrastructure

---

## 2. Diagnostician Agent

Responsibilities

- Perform root cause analysis
- Query troubleshooting knowledge base
- Retrieve previous incident patterns

---

## 3. Remediation Agent

Responsibilities

- Recommend remediation actions
- Execute safe commands
- Apply production guardrails
- Verify recovery

---

## 4. Data Intelligence Agent

Responsibilities

- Translate natural language into SQL
- Query infrastructure database
- Explain results
- Gracefully reject unsupported questions

---

# LangGraph Workflow
```
            ┌──────────────┐
            │    START     │
            └──────┬───────┘
                   │
                   ▼
        ┌────────────────────┐
        │  Monitor Agent     │
        │ (Detect anomalies) │
        └────────┬───────────┘
                 │
                 ▼
        ┌────────────────────┐
        │ Diagnostician      │
        │ (Root cause via RAG│
        │  + logs + context) │
        └────────┬───────────┘
                 │
                 ▼
        ┌────────────────────┐
        │ Remediation Agent  │
        │ (Suggest fix +     │
        │ safety check)      │
        └────────┬───────────┘
                 │
                 ▼
        ┌────────────────────┐
        │ Verification Node  │
        │ (Check system state│
        │  via logs/DB)      │
        └──────┬─────────────┘
               │
        ┌──────┴─────────────┐
        ▼                    ▼
   ┌──────────┐      ┌──────────────┐
   │ SUCCESS  │      │  FAILED      │
   └────┬─────┘      └──────┬───────┘
        │                   │
        ▼                   ▼
    ┌──────┐     ┌──────────────────┐
    │ END  │     │ Back to Diagnose │
    └──────┘     └──────────────────┘
```

---

# Project Structure

```

sentinel_project/
│
├── data/
│
├── knowledge/
│
├── tests/
│
├── src/
│   └── sentinel_project/
│
│       ├── config/
│       ├── database/
│       ├── langgraph_flow/
│       ├── mcp/
│       ├── rag/
│       ├── tools/
│       │
│       ├── **init**.py
│       ├──crew.py
│       ├── main.py
│       ├── query_router.py
│       ├── tests/
│       └── vector_db/
│
├── AGENTS.md
├── build_kb.py
├── pyproject.toml
└── README.md

```

---

# Technologies Used

| Technology | Purpose |
|------------|---------|
| Python | Programming Language |
| CrewAI | Multi-Agent Framework |
| LangGraph | Workflow Orchestration |
| ChromaDB | Vector Database |
| SQLite | Telemetry Database |
| LangChain | RAG Components |
| HuggingFace Embeddings | Vector Embeddings |
| OpenRouter | LLM Provider |
| MCP | System Gateway |

---

# Installation

Clone the repository

```bash
git clone https://github.com/kainat-fareed/sentinel-ai-autonomous-system-health-guardian.git

cd sentinel_project
```

Install dependencies

```bash
uv sync
```

---

# Environment Variables

Create a `.env` file

```env
MODEL=model_name
OPENROUTER_API_KEY=your_openrouter_api_key
```

---

# Build Knowledge Base

```bash
uv run python build_kb.py
```

---

# Run the Project

```bash
uv run crewai run
```

or

```bash
uv run python src/sentinel_project/main.py
```

---

# Run Tests

```bash
uv run python tests/test_db.py

uv run python tests/test_nl2sql.py

uv run python tests/test_rag.py

uv run python tests/test_mcp.py

uv run python tests/test_guardrails.py

uv run python tests/test_langgraph.py

uv run python tests/test_router.py
```

---

# Example Queries

## Database Intelligence

```
Show all active servers.

List incidents from last week.

Which server has the highest CPU usage?

How many servers are active?
```

---

## Incident Investigation

```
CPU usage exceeded 95%.

Database server is down.

Investigate memory leak.

High latency detected.

Diagnose web server failure.
```

---

# Safety Guardrails

The Remediation Agent prevents execution of high-risk commands during critical infrastructure conditions.

Examples of restricted commands include:

- system_reboot
- shutdown
- rm -rf
- format

---

# Knowledge Base

The troubleshooting knowledge base stores operational documentation used by the Diagnostician Agent to perform Retrieval-Augmented Generation (RAG).

---

# Database

The SQLite telemetry database contains infrastructure information including:

- Servers
- Logs
- Incidents

Natural language queries are translated into SQL before execution.

---

# Future Improvements

- LangSmith tracing
- Real-time monitoring
- Docker deployment
- Kubernetes integration
- Prometheus metrics
- Grafana dashboards
- Automated remediation
- Authentication & authorization

---

# License

This project was developed for academic purposes as part of a Multi-Agent AI Systems assignment.
