"""Plain-language receipt rendering."""
from __future__ import annotations


def render_markdown(report: dict) -> str:
    c = report["claim"]
    axes = report["axes"]
    out = []
    out.append(f"# Gate receipt: {c['title']}")
    out.append("")
    out.append(f"- Claim: {c['statement']}")
    out.append(f"- Claim date: {c['claim_date']}")
    out.append(f"- Searched at (UTC): {report['searched_at_utc']}")
    out.append(f"- {report['warning']}")
    out.append("")
    out.append("## Verdict (three independent axes)")
    out.append("")
    out.append(f"- Prior art: **{axes['prior_art']['axis']}** — {axes['prior_art']['detail']}")
    out.append(f"- Checker: **{axes['checker']['axis']}** — {axes['checker'].get('detail', '')}")
    out.append(f"- Headline: **{axes['headline']['axis']}** — {axes['headline'].get('detail', '')}")
    if axes["headline"].get("source_caveat_lines"):
        out.append("")
        out.append(f"Headline checked: \"{axes['headline'].get('headline', '')}\"")
        out.append("Source's own caveat lines:")
        for line in axes["headline"]["source_caveat_lines"]:
            out.append(f"> {line}")
    out.append("")
    out.append("## Safe wording")
    out.append("")
    for line in report["safe_wording"]:
        out.append(f"- {line}")
    out.append("")
    out.append("## Sources searched")
    out.append("")
    out.append("| Source | Status | Queries | Total | Inspected | Notes |")
    out.append("|---|---|---|---|---|---|")
    for s in report["sources"]:
        notes = "; ".join(x for x in [s.get("note", ""), s.get("error", ""),
                                      "INCOMPLETE" if s.get("incomplete") else ""] if x)
        out.append(f"| {s['name']} | {s['status']} | {len(s['queries'])} | "
                   f"{s['total_count'] if s['total_count'] is not None else '—'} | "
                   f"{s['inspected']} | {notes} |")
    out.append("")
    for s in report["sources"]:
        if s["queries"]:
            out.append(f"- {s['name']} queries: " +
                       "; ".join(f"`{q}`" for q in s["queries"]))
    out.append("")
    out.append("## Candidate hits (a hit is a candidate, not a prior claim)")
    out.append("")
    hits = report["hits"]
    if not hits:
        out.append("No candidate hits returned by any source.")
    for h in hits:
        rel = h["relation"] or f"unclassified (suggested: {h['suggested_relation']})"
        out.append(f"- [{h['source']}] {h['title']}")
        out.append(f"  - {h['url']}")
        out.append(f"  - date: {h['date'] or 'unknown'} ({h['date_type']})")
        out.append(f"  - matched: {', '.join(h['matched']) or 'nothing exact'}")
        out.append(f"  - relation: {rel}" +
                   (f" — {h['relation_rationale']}" if h["relation_rationale"] else ""))
        if h["excluded"]:
            out.append(f"  - excluded: {h['excluded']}")
        if h["snippet"]:
            out.append(f"  - snippet: {h['snippet'][:240]}")
    out.append("")
    out.append("## What was NOT checked")
    out.append("")
    for item in report["not_checked"]:
        out.append(f"- {item}")
    out.append("")
    out.append("Prepared with AI assistance. This tool does not prove "
               "mathematics and never declares priority.")
    out.append("")
    return "\n".join(out)
