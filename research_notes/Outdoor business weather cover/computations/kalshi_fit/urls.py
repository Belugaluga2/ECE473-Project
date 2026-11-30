"""List contract/terms URLs and settlement sources for selected weather series."""
import json
import sys
from collections import Counter

sys.stdout.reconfigure(encoding="ascii", errors="replace")
with open(sys.argv[1], encoding="utf-8") as f:
    series = json.load(f)["series"]
want = sys.argv[2:]
c = Counter()
for s in series:
    c[(s.get("contract_url") or "").rsplit("/", 1)[-1]] += 1
print("contract_url basenames:", c.most_common(60))
for s in series:
    if s["ticker"] in want:
        print("\n", s["ticker"], "|", s.get("title"), "|", s.get("frequency"))
        print("  contract_url:", s.get("contract_url"))
        print("  terms_url:", s.get("contract_terms_url"))
        print("  sources:", [(x.get("name"), x.get("url")) for x in (s.get("settlement_sources") or [])])
        print("  tags:", s.get("tags"), "last_updated:", s.get("last_updated_ts"))
        print("  prohib:", s.get("additional_prohibitions"))
