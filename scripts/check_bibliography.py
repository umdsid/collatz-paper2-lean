#!/usr/bin/env python3
"""Check paper/references.tex against Crossref.

For every \\bibitem the script asks Crossref for the best bibliographic match and prints the
entry next to the match (title, journal, volume, pages, year, DOI), with an automatic verdict:
  OK     year, title words and first page agree with the match
  CHECK  something differs: compare the two lines by eye
  BOOK / PREPRINT   not expected in Crossref (books, arXiv): verify by hand
Needs internet access and only the Python standard library.

    python3 scripts/check_bibliography.py                 # writes build/bibliography_check.md
    python3 scripts/check_bibliography.py --parse-only    # only show the parsed entries (offline)
    CROSSREF_MAILTO=you@example.org python3 scripts/check_bibliography.py   # polite pool
"""
import json, os, re, sys, time, urllib.parse, urllib.request

ROOT = os.path.abspath(os.path.join(os.path.dirname(__file__), ".."))
REF = os.path.join(ROOT, "paper", "references.tex")
OUT = os.path.join(ROOT, "build", "bibliography_check.md")

ACCENTS = {r'\"u': "ü", r'\"o': "ö", r"\'e": "é", r"\'a": "á", r"\'E": "É", r"\'\i": "í", r"\c{c}": "ç"}


def clean(tex):
    t = re.sub(r"%.*", "", tex)
    for k, v in ACCENTS.items():
        t = t.replace(k, v)
    t = re.sub(r"\\url\{[^}]*\}", "", t)
    t = re.sub(r"\\cite\{[^}]*\}", "Part I", t)
    t = re.sub(r"\\(emph|textbf|textit)\{([^}]*)\}", r"\2", t)
    t = re.sub(r"\$([^$]*)\$", r"\1", t)
    t = t.replace("--", "-").replace("~", " ").replace("\\", "")
    t = re.sub(r"[{}]", "", t)
    return re.sub(r"\s+", " ", t).strip()


def parse():
    s = open(REF, encoding="utf-8").read()
    body = s[s.index("\\begin{thebibliography}"): s.index("\\end{thebibliography}")]
    items = re.split(r"\\bibitem\{([^}]+)\}", body)[1:]
    out = []
    for key, text in zip(items[0::2], items[1::2]):
        doi = re.search(r"doi\.org/([^\s}]+?)[.}]?(?:\s|$|\})", text)
        out.append({"key": key, "raw": text.strip(), "text": clean(text),
                    "doi": doi.group(1).rstrip(".") if doi else None})
    return out


def get(url):
    req = urllib.request.Request(url, headers={"User-Agent": "bib-check/1.0 (mailto:%s)" % os.environ.get("CROSSREF_MAILTO", "none")})
    with urllib.request.urlopen(req, timeout=30) as r:
        return json.load(r)["message"]


def lookup(e):
    if e["doi"]:
        try:
            return get("https://api.crossref.org/works/" + urllib.parse.quote(e["doi"]))
        except Exception:
            pass
    q = urllib.parse.urlencode({"query.bibliographic": e["text"][:300], "rows": 1})
    items = get("https://api.crossref.org/works?" + q).get("items", [])
    return items[0] if items else None


def describe(m):
    au = ", ".join(a.get("family", "?") for a in m.get("author", [])[:4]) or "(no authors)"
    yr = (m.get("issued", {}).get("date-parts") or [[None]])[0][0]
    return dict(title=(m.get("title") or ["?"])[0], authors=au,
                journal=(m.get("container-title") or [""])[0], volume=m.get("volume", ""),
                issue=m.get("issue", ""), pages=m.get("page", ""), year=yr, doi=m.get("DOI", ""))


def verdict(e, d):
    t = e["text"].lower()
    kind = None
    if re.search(r"arxiv|preprint", t) and not e["doi"]:
        kind = "PREPRINT"
    if re.search(r"\b(ed\.|eds\.|th ed|nd ed|rd ed|springer|wiley|cambridge university press|addison|american mathematical society)\b", t) and not e["doi"] and not d["journal"]:
        kind = "BOOK"
    words = [w for w in re.findall(r"[a-z]{4,}", d["title"].lower())]
    cover = sum(w in t for w in words) / max(1, len(words))
    years = re.findall(r"\b(1[89]\d\d|20\d\d)\b", e["text"])
    year_ok = (not years) or (str(d["year"]) in years)
    first = re.match(r"\d+", d["pages"].replace("--", "-")) if d["pages"] else None
    page_ok = (first is None) or (first.group(0) in e["text"])
    vol_ok = (not d["volume"]) or (d["volume"] in e["text"])
    if kind:
        return kind
    return "OK" if (cover >= 0.7 and year_ok and page_ok and vol_ok) else "CHECK"


def main():
    entries = parse()
    if "--parse-only" in sys.argv:
        for e in entries:
            print("[%s] %s%s" % (e["key"], e["text"], ("   <DOI %s>" % e["doi"]) if e["doi"] else ""))
        print("\n%d entries" % len(entries)); return
    os.makedirs(os.path.dirname(OUT), exist_ok=True)
    lines = ["# Bibliography check against Crossref\n"]
    todo = []
    for e in entries:
        err = "empty"
        try:
            m = lookup(e); time.sleep(0.4)
        except Exception as ex:
            m = None; err = str(ex)
        lines.append("## %s" % e["key"])
        lines.append("- entry: %s" % e["text"])
        if m is None:
            lines.append("- crossref: no result (%s)" % err)
            lines.append("- verdict: **MANUAL**\n"); todo.append((e["key"], "MANUAL")); continue
        d = describe(m); v = verdict(e, d)
        lines.append("- crossref: %s. %s. *%s* %s(%s), %s (%s). doi:%s" % (d["authors"], d["title"], d["journal"], d["volume"], d["issue"], d["pages"], d["year"], d["doi"]))
        lines.append("- verdict: **%s**\n" % v)
        if v != "OK": todo.append((e["key"], v))
        print("%-18s %s" % (e["key"], v))
    lines.append("## Entries to verify by hand\n")
    lines += ["- %s (%s)" % t for t in todo] or ["- none"]
    open(OUT, "w", encoding="utf-8").write("\n".join(lines) + "\n")
    print("\nreport written to", OUT)
    print("to verify by hand:", ", ".join("%s[%s]" % t for t in todo) or "none")


if __name__ == "__main__":
    main()
