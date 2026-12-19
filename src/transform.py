"""Transformations: enrichment + derived fields (pure functions, unit-tested)."""
def enrich(e):
    revenue=round(e["quantity"]*e["unit_price_inr"],2)
    gst=round(revenue*0.18,2)
    return {**e,"revenue_inr":revenue,"gst_inr":gst,"total_inr":round(revenue+gst,2),
            "order_date":str(e["event_ts"])[:10]}
def transform(events): return [enrich(e) for e in events]
