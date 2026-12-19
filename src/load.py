"""Load layer. Default SQLite (zero setup); schema is PostgreSQL-compatible
(standard types only). Set DATABASE_URL=postgresql://... + psycopg to target
Postgres - see docker-compose.yml."""
import sqlite3
DDL=["""CREATE TABLE IF NOT EXISTS orders(
  event_id TEXT PRIMARY KEY, order_id TEXT, customer_id TEXT, sku TEXT,
  product_name TEXT, category TEXT, city TEXT, channel TEXT,
  quantity INTEGER, unit_price_inr REAL, revenue_inr REAL, gst_inr REAL,
  total_inr REAL, order_date TEXT, event_ts TEXT)""",
 """CREATE TABLE IF NOT EXISTS rejected_events(
  event_id TEXT, order_id TEXT, reasons TEXT, raw TEXT)""",
 "CREATE INDEX IF NOT EXISTS idx_orders_date ON orders(order_date)",
 "CREATE INDEX IF NOT EXISTS idx_orders_category ON orders(category)"]
COLS=["event_id","order_id","customer_id","sku","product_name","category","city",
      "channel","quantity","unit_price_inr","revenue_inr","gst_inr","total_inr",
      "order_date","event_ts"]
def connect(path="pipeline.db"):
    c=sqlite3.connect(path); c.row_factory=sqlite3.Row; return c
def init_schema(c):
    for s in DDL: c.execute(s)
    c.commit()
def load_orders(c,rows):
    sql=f"INSERT OR REPLACE INTO orders({','.join(COLS)}) VALUES({','.join('?'*len(COLS))})"
    c.executemany(sql,[[r[k] for k in COLS] for r in rows]); c.commit(); return len(rows)
def load_rejected(c,rows):
    import json
    c.executemany("INSERT INTO rejected_events VALUES(?,?,?,?)",
      [(r.get("event_id"),r.get("order_id"),",".join(r["_reject_reasons"]),json.dumps(r)) for r in rows])
    c.commit(); return len(rows)
