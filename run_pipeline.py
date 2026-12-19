#!/usr/bin/env python3
"""One-command end-to-end run: generate -> validate -> transform -> load -> analyse.
Usage: python3 run_pipeline.py [--events 500] [--db pipeline.db] [--out sample_output/results.json]"""
import argparse, json, os
from src.generator import generate_events
from src.quality import split_valid
from src.transform import transform
from src.load import connect, init_schema, load_orders, load_rejected
from src.analytics import run_all
def main():
    ap=argparse.ArgumentParser(); ap.add_argument("--events",type=int,default=500)
    ap.add_argument("--db",default="pipeline.db"); ap.add_argument("--out",default="sample_output/results.json")
    a=ap.parse_args()
    raw=generate_events(a.events); valid,rejected=split_valid(raw); rows=transform(valid)
    if os.path.exists(a.db): os.remove(a.db)
    c=connect(a.db); init_schema(c)
    loaded=load_orders(c,rows); load_rejected(c,rejected)
    results={"sample_data":True,"note":"Deterministic SAMPLE data (seed=42). No real users or revenue.",
      "run":{"raw_events":len(raw),"valid":len(valid),"rejected":len(rejected),"loaded":loaded},
      "analytics":run_all(c)}
    os.makedirs(os.path.dirname(a.out) or ".",exist_ok=True)
    json.dump(results,open(a.out,"w"),indent=2)
    # dashboard reads the same file
    os.makedirs("demo",exist_ok=True); json.dump(results,open("demo/results.json","w"),indent=2)
    print(json.dumps(results["run"],indent=2)); print("Wrote",a.out,"and demo/results.json")
    return results
if __name__=="__main__": main()
