# QueryPulse — Autonomous SQL & BI Copilot for Messy Enterprise Data

An end-to-end AI-powered data analytics and business intelligence copilot that ingests raw datasets, profiles data quality anomalies, generates and self heals complex SQL queries in a read-only sandbox, optimizes query execution plans and renders interactive visualizations

## Architecture Overview

- **Backend:** FastAPI, DuckDB, PostgreSQL (`pgvector`), LangGraph, Redis
- **Frontend:** Next.js (TypeScript, Tailwind CSS, Recharts)
- **Key Capabilities:**
  - Automated statistical data profiling & schema drift detection
  - Self-healing Text-to-SQL agent with read only sandbox execution
  - `EXPLAIN ANALYZE` query plan analysis & index recommendations
  - Semantic query caching for sub-100 ms repeat analytical queries

## Development Progress

- **Day 1 (3rd December, 2026):** Repository architecture, isolated Python environment, FastAPI + DuckDB core health verification and benchmark logging setup