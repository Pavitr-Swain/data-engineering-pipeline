"""Data-quality validation: every rejected row gets a machine-readable reason."""
from datetime import datetime
REQUIRED=["event_id","order_id","customer_id","sku","quantity","unit_price_inr","event_ts"]
def validate(e):
    reasons=[]
    for f in REQUIRED:
        if e.get(f) in (None,""): reasons.append(f"missing:{f}")
    q=e.get("quantity")
    if isinstance(q,(int,float)) and q<=0: reasons.append("invalid:quantity<=0")
    p=e.get("unit_price_inr")
    if isinstance(p,(int,float)) and p<=0: reasons.append("invalid:unit_price<=0")
    ts=e.get("event_ts")
    if ts:
        try: datetime.fromisoformat(str(ts))
        except ValueError: reasons.append("invalid:event_ts")
    return reasons
def split_valid(events):
    valid,rejected,seen=[],[],set()
    for e in events:
        if e.get("event_id") in seen:
            rejected.append({**e,"_reject_reasons":["duplicate:event_id"]}); continue
        seen.add(e.get("event_id"))
        r=validate(e)
        (rejected if r else valid).append({**e,"_reject_reasons":r} if r else e)
    return valid,rejected
