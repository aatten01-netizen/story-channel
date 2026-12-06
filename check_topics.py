"""Checks topics.json (the story idea list) against CHANNEL-RULES.md and writes TOPICS.md.

Usage: python3 check_topics.py          -> prints ERROR/WARNING lines, exit 1 on any ERROR
       python3 check_topics.py --md     -> also (re)writes TOPICS.md for reading on a phone
"""
import json, pathlib, sys
from check_script import BANNED, words

ROOT = pathlib.Path(__file__).parent
# Printables with a ready traffic kit in the shopify-store repo (traffic/<slug>.md)
PRODUCTS = {
    "budget-planner": "Monthly Budget Planner",
    "cleaning-planner": "Cleaning Planner",
    "emergency-info-binder": "Emergency Info Binder",
    "home-maintenance-log": "Home Maintenance Log",
    "meal-planner": "Weekly Meal Planner",
    "pet-care-log": "Pet Care Log",
    "scam-proof-binder": "Scam-Proof Household Binder",
    "subscription-audit": "Subscription & Bill Audit",
}
SERIES = {"money": "Money mistakes", "scams": "Scams", "home": "Home disasters"}
PATTERNS = {"cost", "mistake", "ordinary", "question"}


def check_idea(idea):
    err, warn = [], []
    tag = idea.get("id", "?")
    t = idea.get("title", "")
    if not t:
        err.append(f"{tag}: no title")
    elif len(t) > 70:
        err.append(f"{tag}: title {len(t)} chars (max 70)")
    elif len(t) > 60:
        warn.append(f"{tag}: title {len(t)} chars (aim 60)")
    if t and t == t.upper():
        err.append(f"{tag}: title all caps")
    if not 1 <= words(idea.get("thumb_text", "")) <= 6:
        err.append(f"{tag}: thumb_text must be 1-6 words")
    h = words(idea.get("hook", ""))
    if not 1 <= h <= 35:
        err.append(f"{tag}: hook is {h} words (1-35)")
    if idea.get("series") not in SERIES:
        err.append(f"{tag}: series must be one of {sorted(SERIES)}")
    if idea.get("pattern") not in PATTERNS:
        err.append(f"{tag}: hook pattern must be one of {sorted(PATTERNS)}")
    if idea.get("product") not in PRODUCTS:
        err.append(f"{tag}: product must be a built printable slug {sorted(PRODUCTS)}")
    if len([s for s in idea.get("sources", []) if "http" in s]) < 2:
        err.append(f"{tag}: needs 2+ linked sources")
    if len(idea.get("beats", [])) < 3:
        err.append(f"{tag}: needs 3+ story beats")
    if len(idea.get("habits", [])) < 2:
        err.append(f"{tag}: needs 2+ 'don't be next' habits")
    blob = " ".join([t, idea.get("thumb_text", ""), idea.get("hook", "")] + idea.get("beats", [])).lower()
    for b in BANNED:
        if b in blob:
            err.append(f"{tag}: banned phrase {b!r}")
    return err, warn


def check_all(data):
    err, warn = [], []
    ideas = data.get("ideas", [])
    if len(ideas) < 10:
        err.append(f"{len(ideas)} ideas (need 10)")
    ids = [i.get("id") for i in ideas]
    if len(set(ids)) != len(ids):
        err.append("duplicate ids")
    for i in ideas:
        e, w = check_idea(i)
        err += e; warn += w
    # upload order: same hook pattern or same series twice in a row is a warning; two scams in a row too
    for a, b in zip(ideas, ideas[1:]):
        if a.get("pattern") == b.get("pattern"):
            warn.append(f"{a.get('id')} -> {b.get('id')}: same hook pattern twice in a row")
        if a.get("series") == b.get("series"):
            warn.append(f"{a.get('id')} -> {b.get('id')}: same series twice in a row")
    return err, warn


def to_md(data):
    out = ["# Story ideas (plan step 7)", "",
           "Generated from `topics.json` by `python3 check_topics.py --md`. Edit the JSON, not this file.",
           "Every idea is a real case with 2+ sources, tied to a printable that is already built.",
           "Order = suggested upload order (series and hook patterns rotate). Ideas 1-3 are the first 3 videos (step 8).",
           ""]
    for n, i in enumerate(data["ideas"], 1):
        out += [f"## {n}. {i['title']}",
                f"**Series:** {SERIES[i['series']]} | **Hook type:** {i['pattern']} | "
                f"**Thumbnail:** {i['thumb_text'].upper()} | **Printable:** {PRODUCTS[i['product']]} "
                f"(kit: shopify-store/traffic/{i['product']}.md)", "",
                f"> {i['hook']}", "", "**Story beats**"]
        out += [f"- {b}" for b in i["beats"]]
        out += ["", "**Don't be next (general tips, not advice)**"]
        out += [f"- {h}" for h in i["habits"]]
        out += ["", "**Sources**"] + [f"- {s}" for s in i["sources"]]
        out += ["", "**Check before scripting**"] + [f"- {c}" for c in i.get("check", [])] + [""]
    return "\n".join(out)


def main(argv):
    data = json.loads((ROOT / "topics.json").read_text())
    err, warn = check_all(data)
    for e in err:
        print("ERROR  ", e)
    for w in warn:
        print("WARNING", w)
    print(f"{len(err)} errors, {len(warn)} warnings")
    if "--md" in argv and not err:
        (ROOT / "TOPICS.md").write_text(to_md(data))
        print("wrote TOPICS.md")
    return 1 if err else 0


if __name__ == "__main__":
    sys.exit(main(sys.argv[1:]))
