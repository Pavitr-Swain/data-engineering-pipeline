import sys, os; sys.path.insert(0, os.path.join(os.path.dirname(__file__),".."))
from src.generator import generate_events
from src.quality import validate, split_valid
from src.transform import enrich
from src.load import connect, init_schema, load_orders
from src.analytics import run_all
def test_generator_deterministic():
    assert generate_events(50)==generate_events(50)
def test_quality_catches_bad_rows():
    bad={"event_id":"x","order_id":"o","customer_id":"","sku":"s","quantity":-1,"unit_price_inr":None,"event_ts":"nope"}
    r=validate(bad); assert "missing:customer_id" in r and "invalid:quantity<=0" in r and "invalid:event_ts" in r
def test_dedupe_and_split():
    ev=generate_events(200); valid,rejected=split_valid(ev)
    assert len(valid)+len(rejected)==len(ev)
    assert any("duplicate:event_id" in r["_reject_reasons"] for r in rejected)
def test_enrich_math():
    e=enrich({"quantity":2,"unit_price_inr":100,"event_ts":"2026-01-05T10:00:00+00:00"})
    assert e["revenue_inr"]==200 and e["gst_inr"]==36 and e["total_inr"]==236 and e["order_date"]=="2026-01-05"
def test_end_to_end_sqlite(tmp_path):
    from src.transform import transform
    valid,_=split_valid(generate_events(300))
    c=connect(str(tmp_path/"t.db")); init_schema(c)
    assert load_orders(c,transform(valid))==len(valid)
    res=run_all(c); assert res["revenue_by_category"] and res["top_products"]
    total=sum(r["revenue_inr"] for r in res["revenue_by_category"])
    assert abs(total-sum(r["revenue_inr"] for r in res["revenue_by_city"]))<0.05
