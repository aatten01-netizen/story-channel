"""Checks a story script against CHANNEL-RULES.md before rendering.

Usage: python3 check_script.py scripts/<story>.json [--short]
Prints ERROR / WARNING lines. Exit code 1 if any ERROR.
Scripts with "sample": true in meta (pipeline tests) skip the product and length rules.
"""
import json, pathlib, re, sys

SCENE_TYPES = {"title", "text", "number", "quote", "timeline", "bars"}
BANNED = ["welcome back", "smash that like", "you won't believe", "you wont believe", "shocking",
          "insane", "gone wrong", "before it's deleted", "before its deleted", "will save you $"]


def words(s):
    return len(str(s).split())


def check(spec, short=False):
    """Return (errors, warnings) lists of strings."""
    err, warn = [], []
    meta = spec.get("meta", {})
    sample = bool(meta.get("sample"))
    scenes = spec.get("scenes", [])
    if short:
        scenes = [s for s in scenes if s.get("short", True)]

    # meta
    title = meta.get("title", "")
    if not title:
        err.append("meta.title missing")
    elif len(title) > 70:
        err.append(f"title is {len(title)} chars (max 70)")
    elif len(title) > 60:
        warn.append(f"title is {len(title)} chars (aim for 60 or less)")
    if title and title == title.upper() and any(c.isalpha() for c in title):
        err.append("title is all caps")
    if words(meta.get("thumb_text", "")) == 0:
        err.append("meta.thumb_text missing")
    elif words(meta["thumb_text"]) > 6:
        err.append(f"thumb_text is {words(meta['thumb_text'])} words (max 6)")
    if not meta.get("description"):
        err.append("meta.description missing")
    tags = meta.get("tags", [])
    if not 5 <= len(tags) <= 15:
        warn.append(f"{len(tags)} tags (aim for 5-15)")

    # sources
    srcs = [s for s in spec.get("sources", []) if "http" in s]
    if len(srcs) < 2:
        err.append(f"{len(srcs)} linked sources (need at least 2)")

    # product
    if not sample and not meta.get("no_product"):   # no_product: store not live yet, so no dead link
        prod = meta.get("product") or {}
        if not prod.get("name") or not prod.get("url"):
            err.append("meta.product needs name and url (use \"url\": \"STORE-LINK\" until the store is live)")
        else:
            first = meta.get("description", "").strip().splitlines()[:1]
            if not first or prod["url"] not in first[0]:
                err.append("description line 1 must contain the product url")
            if scenes and not short and prod["name"].lower() not in scenes[-1].get("say", "").lower():
                warn.append("last scene doesn't say the product name")

    # scenes
    if not scenes:
        err.append("no scenes")
    prev, run = None, 0
    total = 0
    for i, sc in enumerate(scenes, 1):
        tag = f"scene {i}"
        t = sc.get("type")
        if t not in SCENE_TYPES:
            err.append(f"{tag}: unknown type {t!r}")
        say = sc.get("say", "")
        n = words(say)
        total += n
        if n == 0:
            err.append(f"{tag}: empty 'say'")
        elif n > 45:
            err.append(f"{tag}: {n} words of narration (max 45, aim for 40)")
        elif n > 40:
            warn.append(f"{tag}: {n} words of narration (aim for 40)")
        limit = 12 if t == "title" else 14
        if t in ("title", "text", "quote") and words(sc.get("text", "")) > limit:
            err.append(f"{tag}: on-screen text is {words(sc['text'])} words (max {limit})")
        run = run + 1 if t == prev else 1
        if run == 3 and not sc.get("toon"):
            warn.append(f"{tag}: 3 '{t}' scenes in a row")
        prev = t
    if scenes and words(scenes[0].get("say", "")) > 35:
        err.append(f"hook (scene 1) is {words(scenes[0]['say'])} words (max 35)")

    if not sample:
        lo, hi = (75, 140) if short else (900, 2200)
        if not lo <= total <= hi:
            warn.append(f"{total} narration words (aim {lo}-{hi} for a {'Short' if short else 'long video'})")

    # banned phrases
    blob = " ".join([title, meta.get("description", "")] + [s.get("say", "") + " " + str(s.get("text", ""))
                                                              for s in scenes]).lower()
    for b in BANNED:
        if b in blob:
            err.append(f"banned phrase: {b!r}")
    return err, warn


def main(argv):
    args = [a for a in argv if not a.startswith("--")]
    if not args:
        raise SystemExit(__doc__)
    spec = json.loads(pathlib.Path(args[0]).read_text())
    err, warn = check(spec, short="--short" in argv)
    for e in err:
        print("ERROR  ", e)
    for w in warn:
        print("WARNING", w)
    print(f"{len(err)} errors, {len(warn)} warnings")
    return 1 if err else 0


if __name__ == "__main__":
    sys.exit(main(sys.argv[1:]))
