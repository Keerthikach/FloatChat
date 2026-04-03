# FloatChat 🌊

A conversational AI assistant for querying and visualising **ARGO ocean float data**.  
Natural-language questions are translated into SQL via a RAG pipeline and executed against a PostgreSQL database, with results surfaced through an interactive Streamlit dashboard.

---

## Table of Contents

- [Overview](#overview)
- [Architecture](#architecture)
- [Project Structure](#project-structure)
- [Prerequisites](#prerequisites)
- [Installation](#installation)
- [Configuration](#configuration)
- [Data Ingestion](#data-ingestion)
- [Running the API](#running-the-api)
- [Running the Dashboard](#running-the-dashboard)
- [API Reference](#api-reference)
- [Running Tests](#running-tests)

---

## Overview

FloatChat lets oceanographers and researchers ask plain-English questions about ARGO float profiles — such as temperature, salinity, depth range, and geographic position — and get back SQL-queried results without writing a single line of SQL.

**Key capabilities:**

- 🗣️ Natural-language query parsing with automatic filter extraction (bounding box, time range, depth, variables)
- 🔍 RAG pipeline (LangChain + Ollama `llama3.1`) that converts MCP payloads into SQL
- 🗄️ Dual storage: **PostgreSQL** for structured profile records, **ChromaDB** for vector similarity search
- 🌐 FastAPI REST backend with API-key authentication and session management
- 📊 Streamlit frontend with interactive maps and ocean-variable charts

---

## Architecture

```
User (natural language)
        │
        ▼
┌─────────────────────┐
│   Streamlit UI      │  stream.py
│  (Dashboard/Chat)   │
└────────┬────────────┘
         │ HTTP
         ▼
┌─────────────────────┐
│   FastAPI Backend   │  app/
│  /query+execute     │
│  /query  /context   │
└──┬──────────────────┘
   │              │
   ▼              ▼
┌──────┐    ┌──────────────┐
│  MCP │    │  RAG Chain   │  rag/chain.py
│Layer │    │ LangChain +  │
│      │    │ Ollama LLM   │
└──────┘    └──────┬───────┘
                   │
          ┌────────┴────────┐
          ▼                 ▼
   ┌────────────┐   ┌──────────────┐
   │ PostgreSQL │   │   ChromaDB   │
   │  profiles  │   │ vector index │
   └────────────┘   └──────────────┘
          ▲                 ▲
          └────────┬────────┘
                   │
          ┌────────────────┐
          │ Ingest Pipeline│  ingest/
          │  (NetCDF → DB) │
          └────────────────┘
```

---

## Project Structure

```
FloatChat/
├── app/                    # FastAPI application
│   ├── main.py             # App entrypoint
│   ├── routers.py          # API routes
│   ├── models.py           # Pydantic models (BBox, TimeRange, MCPPayload, …)
│   ├── filter_parser.py    # Extracts filters from natural-language queries
│   ├── validators.py       # Filter validation rules
│   ├── session_store.py    # In-memory session management
│   ├── sql_executor.py     # Safe SELECT executor (PostgreSQL)
│   ├── rag_mock.py         # Mock RAG for local dev
│   ├── security.py         # API-key authentication
│   └── settings.py         # App settings (Pydantic)
├── rag/                    # Real RAG pipeline
│   ├── chain.py            # LangChain RetrievalQA + Ollama
│   └── retriever.py        # ChromaDB retriever
├── ingest/                 # Data ingestion pipeline
│   ├── ingest_all.py       # Orchestrates ingestion of all .nc files
│   ├── extract.py          # Extracts metadata from ARGO NetCDF files
│   ├── db_postgres.py      # Bulk save to PostgreSQL
│   └── db_chroma.py        # Bulk save to ChromaDB
├── mcp/                    # MCP contract definitions
│   ├── contract.py         # Example MCP payload
│   └── filler.py           # MCP payload helpers
├── dataa/                  # ARGO NetCDF files (*.nc) — not committed
├── chroma_db/              # ChromaDB persistence directory
├── examples/               # Example request JSON files
├── tests/                  # Pytest test suite
├── stream.py               # Streamlit dashboard
├── requirements.txt        # Full dependency list
├── requirements.local.txt  # Minimal deps for local API dev/testing
└── .env                    # Environment variables (not committed)
```

---

## Prerequisites

| Tool | Version |
|------|---------|
| Python | 3.10+ |
| PostgreSQL | 14+ |
| [Ollama](https://ollama.com/) | latest |
| `llama3.1` model | pulled via Ollama |

Pull the LLM model before starting:

```bash
ollama pull llama3.1
```

---

## Installation

```bash
# 1. Clone the repository
git clone https://github.com/Keerthikach/FloatChat.git
cd FloatChat

# 2. Create and activate a virtual environment
python -m venv .venv
source .venv/bin/activate   # Windows: .venv\Scripts\activate

# 3. Install dependencies
pip install -r requirements.txt
```

For a minimal local dev environment (API only, no heavy ML deps):

```bash
pip install -r requirements.local.txt
```

---

## Configuration

Copy the example environment file and edit it:

```bash
cp .env.example .env   # or create .env manually
```

| Variable | Description | Example |
|----------|-------------|---------|
| `DATABASE_URL` | PostgreSQL connection string | `postgresql+psycopg2://user:pass@localhost:5432/floatchat` |
| `API_KEY` | Bearer token for the REST API | `dev-key` |

Create the `argo_profiles` table in PostgreSQL:

```sql
CREATE TABLE argo_profiles (
    entry_id      TEXT PRIMARY KEY,
    float_id      TEXT,
    profile_time  TIMESTAMP,
    latitude      FLOAT,
    longitude     FLOAT,
    variables     TEXT[],
    depth_range   FLOAT[],
    source_file   TEXT
);
```

---

## Data Ingestion

Place ARGO NetCDF (`*.nc`) files in the `dataa/` directory, then run:

```bash
python -m ingest.ingest_all
```

This will:
1. Parse each `.nc` file and extract float ID, position, time, depth range, and variable list.
2. Bulk-insert structured records into PostgreSQL.
3. Encode metadata as sentence vectors and store them in ChromaDB.

---

## Running the API

```bash
uvicorn app.main:app --reload --port 8000
```

Interactive docs are available at:  
- Swagger UI: <http://localhost:8000/docs>  
- ReDoc: <http://localhost:8000/redoc>

---

## Running the Dashboard

```bash
streamlit run stream.py
```

Opens at <http://localhost:8501>.

---

## API Reference

All protected endpoints require an `x-api-key` header.

### `GET /health`
Returns `{"status": "ok"}`. No authentication required.

---

### `POST /context`
Create or update a user session.

**Body** (`SessionUpsert`):
```json
{
  "session_id": "my-session",
  "user_id": "alice",
  "preferred_units": "metric",
  "notes": "optional note"
}
```

---

### `GET /session/{session_id}`
Retrieve an existing session by ID.

---

### `POST /query`
Parse a natural-language query into an MCP payload (no DB execution).

**Body**:
```json
{
  "session_id": "my-session",
  "query": "Get temperature profiles in the Bay of Bengal between Jan and Mar 2023"
}
```

**Response**: `MCPPayload` with extracted filters and a `vector_schema_hint`.

---

### `POST /query+execute`
End-to-end pipeline: parse → RAG → SQL → PostgreSQL.

**Body**: same as `/query`.

**Response**:
```json
{
  "sql": "SELECT ...",
  "row_count": 42,
  "rows": [...],
  "source_documents": [...],
  "echoed_payload": {...}
}
```

---

### `POST /admin/mock_rag`
Run the mock RAG on a pre-built `MCPPayload`. Useful for testing without Ollama.

---

## Running Tests

```bash
pytest tests/
```

Example test files:
- `tests/test_health.py` — health endpoint smoke test
- `tests/test_flow.py` — end-to-end query flow tests
