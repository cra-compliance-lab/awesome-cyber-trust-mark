#!/usr/bin/env python3
"""A safety net for updates. It finds some mistakes; it does not prove that the list is right.

    python3 tools/check_consistency.py

1. Facts.  Every text listed in tools/facts.json is present in the file named for it, and no text listed
           as retired is left in a page or an image source. Other ways of saying the same thing are not found.
2. Time.   No page or image source uses one of a fixed list of time-bound words ("as of", "currently", ...).
           A sentence can depend on the date without using any of them.
3. Links.  Every relative link and every anchor resolves.
4. Style.  The section sign is not used.

The exit status is 1 if anything is found. See MAINTAINING.md.
"""
import json
import os
import re
import sys
import unicodedata

ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))

# Wording that is true on one day and stale on the next.
TIME_WORDS = [
    r"\bas of\b", r"\blast (checked|reviewed|verified)\b", r"\bstatus checked\b", r"\byou are here\b",
    r"\bcurrently\b", r"\btoday\b", r"\bat present\b", r"\bfor now\b", r"\bso far\b", r"\bupcoming\b",
    r"\bnext deadline\b", r"\b(are|is|will be) due\b", r"\bthis (week|month|year)\b", r"\brecently\b",
    r"\bat the time of writing\b", r"\bopen for comment\b", r"\bcan still be\b", r"\bnot yet (read|summarized)\b",
    r"\b(next|last|past) (week|month|year)\b", r"\barrives? before\b",
    "截至", "目前", "現在", "今天", "最近", "即將", "下一個期限", "還沒到", "下個月", "上個月", "本月", "今年", "明年", "去年",
]
# Pages that record history: a retired text may stay in them.
HISTORY = ("UPDATES.md", "MAINTAINING.md")
# Places where such a word is meant: quotations from the FCC, and the pages that state this very rule.
# (file, text that the line must contain) or (file, None) for a whole file.
TIME_ALLOWED = [
    ("MAINTAINING.md", None),
    ("CONTRIBUTING.md", "Date events, not the present"),
    (".github/pull_request_template.md", "depends on today's date"),
    ("docs/scope.md", "Today's Order adopts"),
    ("docs/scope.md", "we adopt today"),
    ("docs/da-26-1162-comment-map.md", "the word \"currently\""),
]
SECTION_SIGN = chr(0xA7)


def text_files():
    for folder, dirs, files in os.walk(ROOT):
        dirs[:] = [d for d in dirs if not d.startswith(".git") or d == ".github"]
        for name in sorted(files):
            if name.endswith((".md", ".html", ".css")):
                yield os.path.relpath(os.path.join(folder, name), ROOT)


def read(rel):
    with open(os.path.join(ROOT, rel), encoding="utf-8") as handle:
        return handle.read()


def check_facts(problems):
    data = json.loads(read(os.path.join("tools", "facts.json")))
    pages = {rel: read(rel) for rel in text_files()}
    for fact in data["facts"]:
        for item in fact["say"]:
            if item["file"] not in pages:
                problems.append("facts: %s names a file that does not exist: %s" % (fact["id"], item["file"]))
            elif item["text"] not in pages[item["file"]]:
                problems.append("facts: %s: %s does not say: %s" % (fact["id"], item["file"], item["text"]))
        for old in fact.get("retired", []):
            for rel, text in pages.items():
                if rel not in HISTORY and old in text:
                    problems.append("facts: %s: %s still says the retired wording: %s" % (fact["id"], rel, old))


def time_allowed(rel, line):
    for allowed_file, must_contain in TIME_ALLOWED:
        if rel == allowed_file and (must_contain is None or must_contain in line):
            return True
    return False


def strip_data_urls(line):
    return re.sub(r"url\(\"data:[^\"]*\"\)", "", line)


def check_time(problems):
    patterns = [re.compile(p, re.IGNORECASE) for p in TIME_WORDS]
    for rel in text_files():
        if rel.endswith(".css"):
            continue
        for number, line in enumerate(read(rel).splitlines(), 1):
            if time_allowed(rel, line):
                continue
            visible = strip_data_urls(line)
            for pattern in patterns:
                found = pattern.search(visible)
                if found:
                    problems.append("time: %s:%d uses \"%s\"" % (rel, number, found.group(0)))


def slug(heading):
    heading = re.sub(r"\[([^\]]*)\]\([^)]*\)", r"\1", heading)
    heading = re.sub(r"[`*_]", "", heading).strip().lower()
    kept = "".join(ch for ch in heading if ch.isalnum() or ch in " -" or unicodedata.category(ch).startswith("L"))
    return kept.replace(" ", "-")


def check_links(problems):
    pages = [rel for rel in text_files() if rel.endswith(".md")]
    anchors = {}
    for rel in pages:
        body = re.sub(r"```.*?```", "", read(rel), flags=re.S)
        anchors[rel] = {slug(m.group(1)) for m in re.finditer(r"^#{1,6}\s+(.*?)\s*$", body, flags=re.M)}
    for rel in pages:
        body = re.sub(r"```.*?```", "", read(rel), flags=re.S)
        defined = dict(re.findall(r"^\[([^\]]+)\]:\s*(\S+)", body, flags=re.M))
        for label in set(re.findall(r"\]\[([^\]]+)\]", body)):
            if label not in defined:
                problems.append("links: %s uses the undefined reference [%s]" % (rel, label))
        for target in re.findall(r"\]\(([^)\s]+)\)", body):
            if target.startswith(("http://", "https://", "mailto:")):
                continue
            path, _, fragment = target.partition("#")
            full = rel if not path else os.path.normpath(os.path.join(os.path.dirname(rel), path))
            if not os.path.exists(os.path.join(ROOT, full)):
                problems.append("links: %s links to a missing file: %s" % (rel, target))
            elif fragment and full.endswith(".md") and fragment not in anchors.get(full, set()):
                problems.append("links: %s links to a missing heading: %s" % (rel, target))


def check_style(problems):
    for rel in text_files():
        count = read(rel).count(SECTION_SIGN)
        if count:
            problems.append("style: %s uses the section sign %d time(s); write \"Section\" or \"47 CFR\" instead" % (rel, count))


def main():
    problems = []
    check_facts(problems)
    check_time(problems)
    check_links(problems)
    check_style(problems)
    for problem in problems:
        print(problem)
    print("%d problem(s) found." % len(problems) if problems else "Nothing found by these four checks. They are a safety net: read the changed text as well.")
    sys.exit(1 if problems else 0)


if __name__ == "__main__":
    main()
