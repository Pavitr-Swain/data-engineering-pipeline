"""Deterministic sample-event generator (SAMPLE DATA ONLY - no real users)."""
import random
from datetime import datetime, timedelta, timezone
PRODUCTS=[("SKU-100","Wireless Mouse","Electronics",799),("SKU-101","Mechanical Keyboard","Electronics",3499),
("SKU-102","USB-C Hub","Electronics",1899),("SKU-103","Notebook Pack","Stationery",299),
("SKU-104","Desk Lamp","Home",1299),("SKU-105","Water Bottle","Home",499),
("SKU-106","Backpack","Accessories",2199),("SKU-107","Headphones","Electronics",4999)]
CITIES=["Hyderabad","Bengaluru","Mumbai","Chennai","Pune","Delhi"]
CHANNELS=["web","android","ios","partner_api"]
def generate_events(n=500, seed=42, bad_rate=0.04):
    """Return list of raw order-event dicts; ~bad_rate intentionally malformed
    so the data-quality layer has something real to catch."""
    rng=random.Random(seed); start=datetime(2026,1,1,tzinfo=timezone.utc); out=[]
    for i in range(n):
        sku,name,cat,price=rng.choice(PRODUCTS); qty=rng.randint(1,4)
        e={"event_id":f"evt-{i:05d}","order_id":f"ORD-{10000+i}",
           "customer_id":f"CUST-{rng.randint(1,120):04d}","sku":sku,"product_name":name,
           "category":cat,"city":rng.choice(CITIES),"channel":rng.choice(CHANNELS),
           "quantity":qty,"unit_price_inr":price,
           "event_ts":(start+timedelta(hours=rng.randint(0,24*60))).isoformat()}
        r=rng.random()
        if r<bad_rate/4: e["quantity"]=-1
        elif r<bad_rate/2: e["unit_price_inr"]=None
        elif r<3*bad_rate/4: e["event_ts"]="not-a-timestamp"
        elif r<bad_rate: e["customer_id"]=""
        out.append(e)
    # a few exact duplicates to exercise de-duplication
    out+= [dict(out[0]), dict(out[1])]
    return out
