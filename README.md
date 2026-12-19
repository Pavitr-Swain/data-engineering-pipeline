# Data Engineering Pipeline

End-to-end ETL pipeline in pure Python (stdlib) + SQL: ingest sample order
events, validate them with explicit data-quality rules, transform/enrich,
load into a warehouse table, and answer business questions with SQL.

> **Sample data only.** Events are generated deterministically (`seed=42`).
> No real users, orders or revenue. Personal project by
> [Pavitr Kumar Swain](https://github.com/Pavitr-Swain).

**Live demo (sample results):** https://data-engineering-pipeline-demo.vercel.app
— renders the committed `sample_output/results.json`.

## Architecture

```mermaid
flowchart LR
  A[Event generator<br/>CSV/JSON-style events] --> B{Data-quality<br/>validation}
  B -- valid --> C[Transform<br/>revenue, GST, dates]
  B -- rejected + reasons --> R[(rejected_events)]
  C --> D[(orders<br/>SQLite / PostgreSQL schema)]
  D --> E[SQL analytics<br/>category, city, channel, top products]
  E --> F[Demo dashboard<br/>static HTML/JS]
```

## Run it (one command, no dependencies)

```bash
python3 run_pipeline.py            # 500 sample events -> pipeline.db + results.json
python3 run_pipeline.py --events 5000
```

## Tests

```bash
pip install pytest && pytest -q
```

## What it demonstrates

- **Data quality as a first-class step** — every rejected row is stored with
  machine-readable reasons (`missing:customer_id`, `invalid:quantity<=0`,
  `duplicate:event_id`, ...), never silently dropped.
- **De-duplication** by `event_id` (idempotent re-runs via `INSERT OR REPLACE`).
- **Pure, unit-tested transformations** (revenue/GST enrichment).
- **PostgreSQL-compatible schema** — default run uses SQLite for zero setup;
  `docker-compose.yml` provides Postgres 16 + Kafka for the production shape.
- **SQL analytics** in `sql/analytics.sql` and `src/analytics.py`.

## Layout

```
src/generator.py   deterministic sample events (incl. intentionally bad rows)
src/quality.py     validation rules + valid/rejected split
src/transform.py   enrichment
src/load.py        DDL + loaders (SQLite default, Postgres-compatible)
src/analytics.py   SQL queries
run_pipeline.py    one-command runner
tests/             pytest suite
demo/              static dashboard over sample results
sample_output/     committed sample run output
```

## Roadmap

Kafka source instead of generator (see
[kafka-integration-lab](https://github.com/Pavitr-Swain/kafka-integration-lab)),
incremental loads with watermarks, dbt-style models, data-quality report in CI.
