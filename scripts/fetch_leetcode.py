#!/usr/bin/env python3
"""Refresh the LeetCode slice of this list.

Fetches every problem carrying LeetCode's `binary-tree` tag (and the
`binary-search-tree` tag, used to flag BST problems) and compares it with
data/leetcode-binary-tree.json.

    python3 scripts/fetch_leetcode.py            # report drift only
    python3 scripts/fetch_leetcode.py --write    # rewrite the data file

No API key needed: this is the same public endpoint the problemset page uses.
"""
import json
import sys
import time
import urllib.request
from pathlib import Path

ROOT = Path(__file__).resolve().parent.parent
DATA = ROOT / "data" / "leetcode-binary-tree.json"
API = "https://leetcode.com/graphql"
HEADERS = {
    "Content-Type": "application/json",
    "User-Agent": "Mozilla/5.0 (X11; Linux x86_64) AppleWebKit/537.36 Chrome/120 Safari/537.36",
    "Referer": "https://leetcode.com/problemset/",
}

QUERY = """
query($tag: String!, $skip: Int!) {
  questionList(categorySlug: "", limit: 50, skip: $skip, filters: {tags: [$tag]}) {
    totalNum
    data { questionFrontendId title titleSlug difficulty isPaidOnly acRate }
  }
}
"""


def fetch_tag(tag):
    out, skip = [], 0
    while True:
        body = json.dumps({"query": QUERY, "variables": {"tag": tag, "skip": skip}}).encode()
        req = urllib.request.Request(API, data=body, headers=HEADERS)
        with urllib.request.urlopen(req, timeout=30) as r:
            page = json.load(r)["data"]["questionList"]
        out.extend(page["data"])
        skip += 50
        if skip >= page["totalNum"]:
            return out
        time.sleep(1)


def main():
    print("fetching tag: binary-tree")
    bt = fetch_tag("binary-tree")
    print(f"  {len(bt)} problems")
    print("fetching tag: binary-search-tree")
    bst = {q["titleSlug"] for q in fetch_tag("binary-search-tree")}
    print(f"  {len(bst)} problems")

    old = {p["slug"]: p for p in json.loads(DATA.read_text())} if DATA.exists() else {}
    new = {q["titleSlug"]: q for q in bt}

    added = sorted(set(new) - set(old))
    removed = sorted(set(old) - set(new))

    print(f"\n{len(new)} problems now, {len(old)} in the file")
    print(f"added ({len(added)}):")
    for s in added:
        print(f"  + {new[s]['questionFrontendId']}. {new[s]['title']} — {new[s]['difficulty']}")
    print(f"removed ({len(removed)}):")
    for s in removed:
        print(f"  - {old[s]['id']}. {old[s]['title']}")

    if "--write" not in sys.argv:
        print("\nDry run. Re-run with --write to update data/leetcode-binary-tree.json")
        return

    merged = []
    for q in bt:
        prev = old.get(q["titleSlug"], {})
        merged.append({
            "id": int(q["questionFrontendId"]),
            "title": q["title"],
            "slug": q["titleSlug"],
            "url": f"https://leetcode.com/problems/{q['titleSlug']}/",
            "difficulty": q["difficulty"],
            "premium": q["isPaidOnly"],
            "acceptance": round(q["acRate"], 1),
            "is_bst": q["titleSlug"] in bst,
            "starred": prev.get("starred", False),
            "section": prev.get("section", ""),
        })
    merged.sort(key=lambda p: p["id"])
    DATA.write_text(json.dumps(merged, indent=2) + "\n")
    print(f"\nwrote {len(merged)} problems to {DATA.relative_to(ROOT)}")


if __name__ == "__main__":
    main()
