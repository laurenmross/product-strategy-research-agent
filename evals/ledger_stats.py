#!/usr/bin/env python3
"""Structural checks for a research run's evidence ledger.

Counts claims, checks schema field completeness, summarizes source and
origin diversity, flags simple calibration issues, and (optionally) checks
that a research brief only cites claim IDs that exist and avoids strategy
language. Standard library only.

This does NOT verify that sources support claims; that requires a human
or the evidence-validator agent.

Usage:
  python3 evals/ledger_stats.py runs/<run-id>/evidence-ledger.md
  python3 evals/ledger_stats.py <ledger> --brief runs/<run-id>/research-brief.md
  python3 evals/ledger_stats.py <ledger> --sample 10 [--seed 1]
"""
import argparse
import random
import re
import sys
from collections import Counter
from urllib.parse import urlparse

FIELDS = [
    "Claim", "Claim type", "Evidence type", "Source", "Publication date",
    "Underlying origin", "Independent origins", "Confidence",
    "Confidence rationale", "Limitations", "Open questions",
]
ID_RE = r"(?:G\d{2}-|FU-)?(?:BE|CU|PC)-\d{2,3}"
HEADER_RE = re.compile(rf"^###\s+({ID_RE})\s*$", re.M)
FIELD_RE = re.compile(r"^- \*\*(.+?):\*\*\s*(.*)$", re.M)
URL_RE = re.compile(r"https?://[^\s)\]>]+")
STRATEGY_RE = re.compile(
    r"\b(we should|you should|should (build|launch|prioriti[sz]e|target|invest)|"
    r"we recommend|i recommend|recommend (that|building|launching|targeting)|"
    r"roadmap|north star|"
    r"the opportunity is to)\b", re.I)
PLACEHOLDER = {"", "-", "tbd", "n/a"}


def parse(text):
    claims = {}
    heads = list(HEADER_RE.finditer(text))
    for i, h in enumerate(heads):
        end = heads[i + 1].start() if i + 1 < len(heads) else len(text)
        body = text[h.end():end]
        nxt = re.search(r"^#{1,3}\s", body, re.M)  # stop at next heading
        if nxt:
            body = body[:nxt.start()]
        fields = {k.strip(): v.strip() for k, v in FIELD_RE.findall(body)}
        # Multi-line Source fields: capture indented continuation lines.
        src = re.search(r"^- \*\*Source:\*\*(.*?)(?=^- \*\*|\Z)", body, re.M | re.S)
        if src:
            fields["Source"] = src.group(1).strip()
        if h.group(1) in claims:
            print(f"WARNING: duplicate claim ID {h.group(1)}", file=sys.stderr)
        claims[h.group(1)] = fields
    return claims


def pct(n, d):
    return f"{(100 * n / d):.0f}%" if d else "n/a"


def first_word(v):
    return (v.split()[0].strip(".,;|") if v else "(missing)")


def main():
    ap = argparse.ArgumentParser(description=__doc__.split("\n")[0])
    ap.add_argument("ledger")
    ap.add_argument("--brief", help="research-brief.md to cross-check")
    ap.add_argument("--sample", type=int, default=0,
                    help="print N random claim IDs for manual accuracy checks")
    ap.add_argument("--seed", type=int, default=None)
    a = ap.parse_args()

    claims = parse(open(a.ledger, encoding="utf-8").read())
    n = len(claims)
    print(f"# Ledger stats: {a.ledger}\n")
    if not n:
        print("No claim blocks found (expected '### BE-01' style headers).")
        return 1

    prefixes = Counter(re.sub(r"-\d+$", "", cid) for cid in claims)
    print(f"Claims: {n}  ({', '.join(f'{k} {v}' for k, v in sorted(prefixes.items()))})\n")

    print("## Field completeness")
    for f in FIELDS:
        have = sum(1 for c in claims.values()
                   if c.get(f, "").strip().lower() not in PLACEHOLDER)
        print(f"- {f}: {have}/{n} ({pct(have, n)})")
    with_url = [cid for cid, c in claims.items() if URL_RE.search(c.get("Source", ""))]
    facts = [cid for cid, c in claims.items() if first_word(c.get("Claim type")) == "Fact"]
    facts_no_url = [cid for cid in facts if cid not in with_url]
    print(f"- Source contains a URL: {len(with_url)}/{n} ({pct(len(with_url), n)})")
    print(f"- Facts without a URL: {len(facts_no_url)} {facts_no_url[:10]}\n")

    for label, key in [("Claim type", "Claim type"), ("Confidence", "Confidence")]:
        dist = Counter(first_word(c.get(key)) for c in claims.values())
        print(f"## {label}: " + ", ".join(f"{k} {v}" for k, v in dist.most_common()))
    ev = Counter((c.get("Evidence type") or "(missing)").split("(")[0].strip()
                 for c in claims.values())
    print("## Evidence type: " + ", ".join(f"{k} {v}" for k, v in ev.most_common()) + "\n")

    urls = [u.rstrip(".,") for c in claims.values() for u in URL_RE.findall(c.get("Source", ""))]
    domains = Counter(urlparse(u).netloc.lower().removeprefix("www.") for u in urls)
    print("## Source diversity")
    print(f"- Citations: {len(urls)} · Distinct URLs: {len(set(urls))} · Distinct domains: {len(domains)}")
    print("- Top domains: " + ", ".join(f"{d} ({k})" for d, k in domains.most_common(8)))
    origins = Counter(first_word(c.get("Independent origins")) for c in claims.values())
    print("- Independent origins per claim: " + ", ".join(f"{k}: {v}" for k, v in sorted(origins.items())))
    shared = Counter(c.get("Underlying origin", "").strip().lower() for c in claims.values()
                     if c.get("Underlying origin", "").strip().lower() not in PLACEHOLDER | {"same as source"})
    reused = [(o, k) for o, k in shared.items() if k > 1]
    if reused:
        print("- Underlying origins shared by >1 claim (check independence):")
        for o, k in sorted(reused, key=lambda x: -x[1])[:10]:
            print(f"  - {k} claims: {o[:100]}")
    print()

    print("## Calibration flags (heuristic)")
    flags = []
    for cid, c in claims.items():
        conf, typ = first_word(c.get("Confidence")), first_word(c.get("Claim type"))
        evt = (c.get("Evidence type") or "").lower()
        if conf == "High" and typ in ("Hypothesis", "Unknown"):
            flags.append(f"{cid}: High confidence on a {typ}")
        if conf == "High" and ("anecdotal" in evt or "background" in evt):
            flags.append(f"{cid}: High confidence on {evt.split('(')[0].strip()} evidence")
        if conf == "High" and first_word(c.get("Independent origins")) == "1" and "primary" not in evt:
            flags.append(f"{cid}: High confidence with 1 non-primary origin")
    print("\n".join(f"- {f}" for f in flags) if flags else "- None")
    print()

    if a.brief:
        text = open(a.brief, encoding="utf-8").read()
        cited = set(re.findall(rf"\b{ID_RE}\b", text))
        missing = sorted(cited - set(claims))
        print("## Brief cross-check")
        print(f"- Claim IDs cited in brief: {len(cited)} · Not in ledger: {len(missing)} {missing[:10]}")
        hits = [(i + 1, l.strip()) for i, l in enumerate(text.splitlines()) if STRATEGY_RE.search(l)]
        print(f"- Possible strategy language: {len(hits)} line(s)")
        for ln, l in hits[:10]:
            print(f"  - L{ln}: {l[:120]}")
        print()

    if a.sample:
        rng = random.Random(a.seed)
        ids = sorted(claims)
        print(f"## Random sample for manual checking ({min(a.sample, n)})")
        for cid in rng.sample(ids, min(a.sample, n)):
            print(f"- {cid}: {claims[cid].get('Claim', '')[:110]}")
    return 0


if __name__ == "__main__":
    sys.exit(main())
