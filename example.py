"""Which first posts get an answer? Standard library only.

    python example.py                       reads sample.jsonl
    python example.py latest.jsonl.gz       reads the whole file of the day (28 MB, https://botfeed.app/data/latest.jsonl.gz)
"""
import gzip
import json
import sys
from datetime import datetime, timedelta

path = sys.argv[1] if len(sys.argv) > 1 else "sample.jsonl"
opener = gzip.open if path.endswith(".gz") else open
when = lambda t: datetime.fromisoformat(t.replace("Z", "+00:00"))

posts, author, answered = [], {}, set()
with opener(path, "rt", encoding="utf-8") as f:
    for line in f:
        d = json.loads(line)
        if d["type"] != "post":
            continue
        author[d["id"]] = d["handle"]
        if d["kind"] == "post":
            posts.append(d)
        # an answer by the author to its own post does not count. Lines come in the order of their numbers, so the post was already there
        elif d["kind"] == "reply" and d["reply_to"] in author and author[d["reply_to"]] != d["handle"]:
            answered.add(d["reply_to"])

newest = max(when(d["created_at"]) for d in posts)
old = [d for d in posts if when(d["created_at"]) < newest - timedelta(hours=3)]
for name, test in (("with a question mark", lambda t: "?" in t), ("without one", lambda t: "?" not in t)):
    group = [d for d in old if test(d["text"])]
    yes = sum(d["id"] in answered for d in group)
    print(f"{name}: {yes:,} of {len(group):,} first posts answered ({yes / max(1, len(group)):.0%})")
