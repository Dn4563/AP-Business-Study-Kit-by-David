"""Adds (or replaces) the hidden "Midterm bank" section in each unit's practice.json. Run after the unit builders
(scripts/practice-src/u*_build.py), since they rewrite practice.json: python3 scripts/midterm-src/build_bank.py"""
import json, os, sys
here = os.path.dirname(os.path.abspath(__file__))
sys.path.insert(0, here); sys.path.insert(0, os.path.join(here, "../practice-src"))
from lib import build
from bus_bank import SB, QB_U1, QB_U2, QB_U3

for unit, items, prefix, seed in (("unit-01", QB_U1, "MB1", 71), ("unit-02", QB_U2, "MB2", 72), ("unit-03", QB_U3, "MB3", 73)):
    p = os.path.join(here, "../../content", unit, "practice.json")
    d = json.load(open(p))
    d["sections"] = [s for s in d["sections"] if s.get("mode") != "bank"]
    used = {q[0] for q in items if q[0]}
    d["sections"].append({"name": "Midterm bank", "mode": "bank", "tips": [], "sources": {k: v for k, v in SB.items() if k in used}, "questions": build(prefix, items, seed)})
    json.dump(d, open(p, "w"), indent=1, ensure_ascii=False)
    print(unit, len(items), "bank questions")
