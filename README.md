# Domain Intelligence Pipeline

A multi-agent RAG system for domain-specific equipment validation and diagnostics.

Built to demonstrate how LLMs can reason over structured technical knowledge — not just retrieve it.

## Architecture

```
Input (equipment record)
        │
        ▼
┌───────────────┐
│  Validator    │  ← checks data completeness, flags missing/anomalous fields
└──────┬────────┘
       │
       ▼
┌───────────────┐
│   Curator     │  ← queries RAG knowledge base, retrieves relevant context
└──────┬────────┘
       │
       ▼
┌───────────────┐
│   Analyzer    │  ← reasons over data + context, generates diagnosis
└──────┬────────┘
       │
       ▼
┌───────────────┐
│   Reporter    │  ← formats structured output (JSON + human-readable)
└───────────────┘
```

## What each agent does

| Agent | Role | Output |
|-------|------|--------|
| Validator | Checks input completeness and data quality | Quality flags + score |
| Curator | RAG retrieval from domain knowledge base | Relevant chunks + citations |
| Analyzer | LLM reasoning over data + retrieved context | Diagnosis + confidence |
| Reporter | Structured report generation | JSON + Markdown report |

## Stack

- **LLM**: Anthropic Claude (claude-sonnet-4-6)
- **Embeddings**: BAAI/bge-large-en-v1.5
- **Vector store**: FAISS (local)
- **Orchestration**: Pure Python, no framework lock-in

## Demo

The demo uses HVAC equipment data (no proprietary data).

```bash
pip install -r requirements.txt
python demo/run_demo.py
```

## Project structure

```
├── agents/
│   ├── validator.py      # data quality checks
│   ├── curator.py        # RAG retrieval
│   ├── analyzer.py       # LLM reasoning
│   └── reporter.py       # output formatting
├── rag/
│   └── knowledge_base.py # embedding + retrieval
├── demo/
│   └── run_demo.py       # end-to-end demo with sample data
└── requirements.txt
```

## Key design decisions

- **No LangChain/LlamaIndex** — agents are plain Python classes; easier to debug and extend
- **Validator runs first** — bad data caught before hitting the LLM saves tokens and prevents hallucinations
- **RAG before reasoning** — Curator fetches context before Analyzer runs, keeping prompts grounded
- **Structured output enforced** — Anthropic tool use with strict JSON schema, not free-text parsing
