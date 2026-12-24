"""Core logic for the gate tool. Standard library only.

Three independent verdict axes, never inferred from each other:
  prior-art axis, checker axis, headline axis.
A hit from a search index is a candidate, not a prior claim: only a
human-confirmed relation classification can move the prior-art verdict.
Incomplete required searches fail closed to UNRESOLVED.
"""
from __future__ import annotations

import hashlib
import json
import re
import subprocess
import time
import urllib.error
import urllib.parse
import urllib.request
import xml.etree.ElementTree as ET
from dataclasses import asdict, dataclass, field
from datetime import datetime, timezone

USER_AGENT = "gate-tool/0.1 (claim checker; stdlib)"

RELATIONS = {
    "EXACT_PRIOR", "IMPLIES_CLAIM", "RELATED_BUT_DIFFERENT",
    "LATER_THAN_CLAIM", "OWN_WORK", "UNCERTAIN_NEEDS_HUMAN",
}

STRONG_HEADLINE_WORDS = [
    "proves", "proved", "proof of", "solves", "solved", "breakthrough",
    "first ever", "first-ever", "cracks", "cracked",
]
CAVEAT_PHRASES = [
    "rough notes", "working ideas", "as is", "without warranty",
    "unrefereed", "not peer reviewed", "not peer-reviewed", "preliminary",
    "exploratory", "not a proposal", "no warranty", "draft",
]


# ---------------------------------------------------------------- models
@dataclass
class Hit:
    source: str
    title: str
    url: str
    date: str | None = None          # ISO date/datetime, public timestamp
    date_type: str = ""
    snippet: str = ""
    matched: list = field(default_factory=list)
    suggested_relation: str = "UNCERTAIN_NEEDS_HUMAN"
    relation: str | None = None      # human-confirmed relation
    relation_rationale: str = ""
    excluded: str = ""               # non-empty => listed but excluded


@dataclass
class SourceResult:
    name: str
    required: bool = True
    status: str = "not_run"          # ok | error | not_run
    queries: list = field(default_factory=list)
    total_count: int | None = None
    inspected: int = 0
    incomplete: bool = False
    http_status: int | None = None
    auth_mode: str = "none"
    error: str = ""
    note: str = ""


@dataclass
class Claim:
    id: str
    title: str
    statement: str
    claim_date: str                  # ISO date the claim was made
    identifiers: list = field(default_factory=list)   # e.g. ["A263107"]
    values: list = field(default_factory=list)        # e.g. ["4451211"]
    terms: list = field(default_factory=list)         # search terms
    synonyms: list = field(default_factory=list)
    own_repos: list = field(default_factory=list)     # exact owner/repo
    primary_repos: list = field(default_factory=list) # owner/repo to read directly
    headline: str = ""
    source_repo: str = ""            # owner/repo the headline is about
    headline_confirmed_overstated: bool = False
    checker: dict = field(default_factory=dict)
    classifications: list = field(default_factory=list)
    queries: dict = field(default_factory=dict)       # per-source overrides
    scope_caveats: list = field(default_factory=list)

    @classmethod
    def from_dict(cls, d):
        known = {f for f in cls.__dataclass_fields__}
        return cls(**{k: v for k, v in d.items() if k in known})


# ---------------------------------------------------------------- helpers
def value_variants(v: str) -> list:
    """Formatting variants of an exact value: commas, spaces, unicode minus."""
    out = {v, v.replace(",", ""), v.replace("-", "−"), v.replace("−", "-")}
    digits = v.replace(",", "").replace(" ", "")
    if digits.isdigit() and len(digits) > 4:
        out.add(f"{int(digits):,}")                    # 4,451,211
        out.add(f"{int(digits):,}".replace(",", " "))  # 4 451 211
    return sorted(out)


def norm(s: str) -> str:
    return re.sub(r"\s+", " ", (s or "").lower().replace("−", "-"))


def matched_terms(claim: Claim, text: str) -> list:
    t = norm(text)
    hits = []
    for ident in claim.identifiers:
        if norm(ident) in t:
            hits.append(f"identifier:{ident}")
    for v in claim.values:
        for var in value_variants(v):
            if norm(var) in t:
                hits.append(f"value:{v}")
                break
    for term in claim.terms + claim.synonyms:
        if norm(term) in t:
            hits.append(f"term:{term}")
    return hits


def parse_date(s):
    if not s:
        return None
    try:
        return datetime.fromisoformat(str(s).replace("Z", "+00:00")).date()
    except ValueError:
        m = re.match(r"(\d{4})-(\d{2})-(\d{2})", str(s))
        if m:
            from datetime import date
            return date(int(m[1]), int(m[2]), int(m[3]))
        m = re.match(r"(\d{4})", str(s))
        if m:
            from datetime import date
            return date(int(m[1]), 1, 1)
    return None


def suggest_relation(claim: Claim, hit: Hit) -> str:
    url = hit.url.lower()
    for repo in claim.own_repos:
        if repo.lower() in url:
            return "OWN_WORK"
    hd, cd = parse_date(hit.date), parse_date(claim.claim_date)
    if hd and cd:
        if hd > cd:
            return "LATER_THAN_CLAIM"
        if hd == cd:
            return "UNCERTAIN_NEEDS_HUMAN"   # same-day: never auto-decide
    has_ident = any(m.startswith("identifier:") for m in hit.matched)
    has_value = any(m.startswith("value:") for m in hit.matched)
    if has_ident and has_value:
        return "UNCERTAIN_NEEDS_HUMAN"       # exact candidate: human must confirm
    return "RELATED_BUT_DIFFERENT" if hit.matched else "UNCERTAIN_NEEDS_HUMAN"


def apply_classifications(claim: Claim, hits: list) -> None:
    for hit in hits:
        hit.suggested_relation = suggest_relation(claim, hit)
        if hit.suggested_relation == "OWN_WORK":
            hit.excluded = "claimant's own repository (listed, not counted)"
            hit.relation = "OWN_WORK"
        for c in claim.classifications:
            needle = (c.get("match_url_contains") or "").lower()
            if needle and needle in hit.url.lower():
                rel = c.get("relation", "")
                if rel in RELATIONS:
                    hit.relation = rel
                    hit.relation_rationale = c.get("rationale", "")
                    if rel == "OWN_WORK":
                        hit.excluded = "classified own work by human (listed, not counted)"


# ---------------------------------------------------------------- transport
def http_get(url: str, accept: str = "application/json", timeout=30):
    """Return (status, text). Injectable in tests via run_gate(transport=...)."""
    req = urllib.request.Request(url, headers={
        "User-Agent": USER_AGENT, "Accept": accept})
    try:
        with urllib.request.urlopen(req, timeout=timeout) as r:
            return r.status, r.read().decode("utf-8", "replace")
    except urllib.error.HTTPError as e:
        return e.code, e.read().decode("utf-8", "replace")[:2000]
    except Exception as e:  # DNS, timeout, TLS...
        return 0, f"{type(e).__name__}: {e}"


def build_queries(claim: Claim) -> dict:
    """Default query sets per source; claim.queries overrides any source."""
    ident = claim.identifiers[0] if claim.identifiers else ""
    term = claim.terms[0] if claim.terms else claim.title
    vals = claim.values[:3]
    gh_repo, gh_commit = [], []
    if ident:
        gh_repo.append(ident)
        gh_commit.append(ident)
    for v in vals:
        gh_repo.append(f'"{v}" {term}' if term else f'"{v}"')
        gh_commit.append(f'"{v}"')
    if term:
        gh_repo.append(term)
        gh_commit.append(term)
    for s in claim.synonyms[:2]:
        gh_repo.append(s)
    q = {
        "github_repositories": gh_repo[:6],
        "github_commits": gh_commit[:6],
        "gitlab_projects": ([ident] if ident else []) + ([term] if term else []),
        "oeis": ([f"id:{ident}"] if ident else []) + vals[:2],
        "arxiv": [term] + ([ident] if ident else []),
        "zenodo": ([ident] if ident else []) + ([term] if term else []),
        "crossref": [term] + ([ident] if ident else []),
    }
    for k, v in (claim.queries or {}).items():
        q[k] = v
    return q


# ---------------------------------------------------------------- sources
class Sources:
    def __init__(self, claim, transport=http_get, per_page=10, pause=1.0):
        self.claim = claim
        self.get = transport
        self.per_page = per_page
        self.pause = pause
        self.results = []
        self.hits = []

    def _record(self, res: SourceResult, hits):
        for h in hits:
            h.matched = matched_terms(self.claim, f"{h.title} {h.snippet} {h.url}")
        self.hits.extend(hits)
        res.inspected = len(hits)
        self.results.append(res)
        return res

    def _fail(self, res, status, body):
        res.status = "error"
        res.http_status = status or None
        res.error = (body or "")[:300].replace("\n", " ")
        if status in (403, 429):
            res.error += " (rate limited; hard stop for this provider this run)"
        self.results.append(res)
        return res

    def _github_search(self, kind, q, res, max_pages=5):
        """Paginate a GitHub search; truncation marks the source incomplete."""
        items, total = [], 0
        for page in range(1, max_pages + 1):
            url = (f"https://api.github.com/search/{kind}?q="
                   + urllib.parse.quote(q)
                   + f"&per_page=30&page={page}")
            status, body = self.get(url, "application/vnd.github+json")
            res.http_status = status
            if status != 200:
                return items, total, status, body
            d = json.loads(body)
            if d.get("incomplete_results"):
                # GitHub flags some searches incomplete transiently; retry once.
                time.sleep(max(self.pause, 3))
                status, body = self.get(url, "application/vnd.github+json")
                res.http_status = status
                if status != 200:
                    return items, total, status, body
                d = json.loads(body)
            total = d.get("total_count", 0)
            res.incomplete = res.incomplete or bool(d.get("incomplete_results"))
            batch = d.get("items", [])
            items.extend(batch)
            if len(items) >= total or not batch:
                break
            time.sleep(self.pause)
        if len(items) < total:
            res.incomplete = True
            res.note = (res.note + f" truncated: inspected {len(items)} of "
                        f"{total} for query {q!r}").strip()
        return items, total, 200, ""

    def github_repositories(self, queries):
        res = SourceResult("github_repositories", queries=queries)
        hits, total = [], 0
        for q in queries:
            items, qtotal, status, body = self._github_search(
                "repositories", q, res)
            if status != 200:
                return self._fail(res, status, body)
            total += qtotal
            for it in items:
                hits.append(Hit(
                    "github_repositories", it.get("full_name", ""),
                    it.get("html_url", ""), it.get("created_at"),
                    "repository created",
                    (it.get("description") or "")[:300]))
            time.sleep(self.pause)
        res.status, res.total_count = "ok", total
        res.note = "repository names/descriptions only; README contents not indexed here"
        return self._record(res, _dedupe(hits))

    def github_commits(self, queries):
        res = SourceResult("github_commits", queries=queries)
        hits, total = [], 0
        for q in queries:
            items, qtotal, status, body = self._github_search(
                "commits", q, res)
            if status != 200:
                return self._fail(res, status, body)
            total += qtotal
            for it in items:
                c = it.get("commit", {})
                repo = it.get("repository", {}).get("full_name", "")
                hits.append(Hit(
                    "github_commits", f"{repo}: {(c.get('message') or '').splitlines()[0][:120] if c.get('message') else ''}",
                    it.get("html_url", ""),
                    (c.get("committer") or {}).get("date"),
                    "commit committer date (forgeable; push date not exposed)",
                    (c.get("message") or "")[:300]))
            time.sleep(self.pause)
        res.status, res.total_count = "ok", total
        res.note = "commit messages only; commit diffs are NOT searched by this API"
        return self._record(res, _dedupe(hits))

    def github_code(self):
        # Code search needs authentication; without a token it is NOT checked.
        res = SourceResult("github_code", required=False, status="not_run",
                           note="requires authentication; not run in this mode")
        self.results.append(res)
        return res

    def gitlab_projects(self, queries):
        res = SourceResult("gitlab_projects", queries=queries)
        hits = []
        for q in queries:
            url = ("https://gitlab.com/api/v4/projects?simple=true&per_page="
                   f"{self.per_page}&search=" + urllib.parse.quote(q))
            status, body = self.get(url)
            res.http_status = status
            if status != 200:
                return self._fail(res, status, body)
            for it in json.loads(body):
                hits.append(Hit("gitlab_projects",
                                it.get("path_with_namespace", ""),
                                it.get("web_url", ""), it.get("created_at"),
                                "project created",
                                (it.get("description") or "")[:300]))
            time.sleep(self.pause)
        res.status = "ok"
        res.note = "gitlab.com only; other GitLab instances not searched"
        return self._record(res, _dedupe(hits))

    def oeis(self, queries):
        res = SourceResult("oeis", queries=queries)
        hits = []
        for q in queries:
            url = "https://oeis.org/search?fmt=json&q=" + urllib.parse.quote(q)
            status, body = self.get(url)
            res.http_status = status
            if status != 200:
                return self._fail(res, status, body)
            try:
                entries = json.loads(body) or []
            except json.JSONDecodeError:
                entries = []
            for e in entries[: self.per_page]:
                num = e.get("number")
                comments = " ".join(e.get("comment") or [])[:400]
                hits.append(Hit(
                    "oeis", f"A{num:06d}: {(e.get('name') or '')[:140]}" if num else (e.get("name") or ""),
                    f"https://oeis.org/A{num:06d}" if num else "https://oeis.org/",
                    e.get("created"), "OEIS entry created",
                    f"{e.get('name') or ''} {comments}"))
            time.sleep(self.pause)
        res.status = "ok"
        res.note = "OEIS can be stale; absence here is not evidence a value is open"
        return self._record(res, _dedupe(hits))

    def arxiv(self, queries):
        res = SourceResult("arxiv", queries=queries)
        hits = []
        for q in queries:
            url = ("https://export.arxiv.org/api/query?search_query=all:"
                   + urllib.parse.quote(f'"{q}"')
                   + f"&start=0&max_results={self.per_page}")
            status, body = self.get(url, "application/atom+xml")
            res.http_status = status
            if status != 200:
                return self._fail(res, status, body)
            ns = {"a": "http://www.w3.org/2005/Atom"}
            try:
                root = ET.fromstring(body)
            except ET.ParseError as e:
                return self._fail(res, status, f"XML parse error: {e}")
            for entry in root.findall("a:entry", ns):
                title = (entry.findtext("a:title", "", ns) or "").strip()
                link = entry.findtext("a:id", "", ns) or ""
                published = entry.findtext("a:published", "", ns)
                summary = (entry.findtext("a:summary", "", ns) or "")[:300]
                hits.append(Hit("arxiv", title[:160], link, published,
                                "arXiv v1 submitted", summary))
            time.sleep(self.pause)
        res.status = "ok"
        res.note = "title/abstract/metadata search, not full text"
        return self._record(res, _dedupe(hits))

    def zenodo(self, queries):
        res = SourceResult("zenodo", queries=queries)
        hits = []
        for q in queries:
            url = ("https://zenodo.org/api/records?size="
                   f"{self.per_page}&q=" + urllib.parse.quote(q))
            status, body = self.get(url)
            res.http_status = status
            if status != 200:
                return self._fail(res, status, body)
            for it in (json.loads(body).get("hits", {}).get("hits", [])):
                md = it.get("metadata", {})
                hits.append(Hit("zenodo", (md.get("title") or "")[:160],
                                it.get("links", {}).get("self_html")
                                or f"https://zenodo.org/records/{it.get('id')}",
                                md.get("publication_date") or it.get("created"),
                                "Zenodo publication date",
                                re.sub(r"<[^>]+>", " ", md.get("description") or "")[:300]))
            time.sleep(self.pause)
        res.status = "ok"
        return self._record(res, _dedupe(hits))

    def crossref(self, queries):
        res = SourceResult("crossref", queries=queries)
        hits = []
        for q in queries:
            url = ("https://api.crossref.org/works?mailto=gate-tool@example.com&rows="
                   f"{self.per_page}&select=title,DOI,published,URL&query="
                   + urllib.parse.quote(q))
            status, body = self.get(url)
            res.http_status = status
            if status != 200:
                return self._fail(res, status, body)
            for it in json.loads(body).get("message", {}).get("items", []):
                dp = (it.get("published", {}).get("date-parts") or [[None]])[0]
                date = "-".join(f"{int(x):02d}" if i else str(x)
                                for i, x in enumerate(dp) if x) or None
                hits.append(Hit("crossref",
                                ((it.get("title") or [""])[0])[:160],
                                it.get("URL", ""), date, "published", ""))
            time.sleep(self.pause)
        res.status = "ok"
        res.note = "published-paper metadata; relevance ranking is loose, hits are candidates"
        return self._record(res, _dedupe(hits))

    def primary_repos(self, repos):
        """Read primary authors' READMEs directly; claims hide there."""
        res = SourceResult("primary_repo_readmes", queries=repos)
        hits = []
        for repo in repos:
            url = f"https://api.github.com/repos/{repo}/readme"
            status, body = self.get(url, "application/vnd.github.raw+json")
            res.http_status = status
            if status != 200:
                return self._fail(res, status, f"{repo}: {body}")
            matched = matched_terms(self.claim, body)
            lines = [ln.strip() for ln in body.splitlines()
                     if matched_terms(self.claim, ln)][:5]
            hits.append(Hit("primary_repo_readmes", f"{repo} README",
                            f"https://github.com/{repo}", None,
                            "current README (undated; check commit history)",
                            " | ".join(lines)[:400]))
            hits[-1].matched = matched
            time.sleep(self.pause)
        res.status = "ok"
        return self._record(res, hits)


def _dedupe(hits):
    seen, out = set(), []
    for h in hits:
        if h.url not in seen:
            seen.add(h.url)
            out.append(h)
    return out


# ---------------------------------------------------------------- checker
def run_checker(claim: Claim) -> dict:
    cfg = claim.checker or {}
    cmd = cfg.get("command")
    if not cmd:
        return {"axis": "CHECKER_NOT_RUN", "detail": "no checker command provided"}
    timeout = int(cfg.get("timeout_seconds", 120))
    started = time.time()
    try:
        p = subprocess.run(cmd, shell=isinstance(cmd, str), capture_output=True,
                           text=True, timeout=timeout,
                           cwd=cfg.get("cwd") or None)
        out, code = (p.stdout or "") + (p.stderr or ""), p.returncode
    except subprocess.TimeoutExpired:
        return {"axis": "CHECKER_FAILED", "detail": f"timed out after {timeout}s",
                "command": cmd}
    except Exception as e:
        return {"axis": "CHECKER_FAILED", "detail": f"{type(e).__name__}: {e}",
                "command": cmd}
    expected = cfg.get("expected_substrings") or []
    missing = [s for s in expected if s not in out]
    result = {
        "command": cmd, "exit_code": code,
        "duration_seconds": round(time.time() - started, 2),
        "stdout_sha256": hashlib.sha256(out.encode()).hexdigest(),
        "output_tail": out[-2000:],
        "expected_substrings": expected, "missing_expected": missing,
        "alignment_attested": bool(cfg.get("alignment_attested")),
    }
    if code != 0:
        result["axis"] = "CHECKER_FAILED"
        result["detail"] = f"exit code {code}"
    elif missing:
        result["axis"] = "CHECKER_FAILED"
        result["detail"] = f"exit 0 but expected output missing: {missing}"
    elif expected and cfg.get("alignment_attested"):
        result["axis"] = "CHECKER_PASSED_EXACT_OUTPUT"
        result["detail"] = "exit 0, expected output present, alignment human-attested"
    else:
        result["axis"] = "CHECKER_PASSED_BUT_ALIGNMENT_UNCONFIRMED"
        result["detail"] = ("exit 0"
                            + (", expected output present" if expected else ", no expected output specified")
                            + "; whether it checks exactly this statement is not human-confirmed")
    return result


# ---------------------------------------------------------------- headline
def check_headline(claim: Claim, transport=http_get) -> dict:
    if not claim.headline or not claim.source_repo:
        return {"axis": "HEADLINE_NOT_CHECKED",
                "detail": "no headline/source repo provided"}
    url = f"https://api.github.com/repos/{claim.source_repo}/readme"
    status, body = transport(url, "application/vnd.github.raw+json")
    if status != 200:
        return {"axis": "HEADLINE_NOT_CHECKED",
                "detail": f"source README fetch failed: HTTP {status}"}
    strong = [w for w in STRONG_HEADLINE_WORDS if w in norm(claim.headline)]
    caveats = []
    for phrase in CAVEAT_PHRASES:
        for line in body.splitlines():
            if phrase in norm(line) and line.strip():
                txt = line.strip()[:200]
                if txt not in caveats:
                    caveats.append(txt)
                break
    out = {"headline": claim.headline, "source_repo": claim.source_repo,
           "strong_words": strong, "source_caveat_lines": caveats[:6]}
    if strong and caveats and claim.headline_confirmed_overstated:
        out["axis"] = "HEADLINE_OVERSTATED_VS_SOURCE"
        out["detail"] = "human-confirmed: headline is stronger than the source's own caveats"
    elif strong and caveats:
        out["axis"] = "HEADLINE_FLAGGED_NEEDS_HUMAN"
        out["detail"] = "strong headline words vs source caveats; human must judge"
    else:
        out["axis"] = "HEADLINE_MATCHES_SOURCE"
        out["detail"] = "no strong-word/caveat mismatch detected (not a proof of accuracy)"
    return out


# ---------------------------------------------------------------- verdict
def prior_art_axis(claim, source_results, hits, strict=False) -> dict:
    failed = [r.name for r in source_results
              if (r.required or strict) and (r.status != "ok" or r.incomplete)]
    exact_prior = [h for h in hits if h.relation in ("EXACT_PRIOR", "IMPLIES_CLAIM")
                   and not h.excluded]
    unclassified_exact = [
        h for h in hits if not h.excluded and h.relation is None
        and any(m.startswith("identifier:") for m in h.matched)
        and any(m.startswith("value:") for m in h.matched)]
    if exact_prior:
        return {"axis": "PRIOR_CLAIM_FOUND",
                "detail": "human-confirmed prior claim(s) found; credit them, "
                          "label yours an independent reproduction at most",
                "prior_hits": [h.url for h in exact_prior]}
    if failed:
        return {"axis": "UNRESOLVED_INCOMPLETE_SEARCH",
                "detail": f"required source(s) incomplete/failed: {', '.join(failed)}; "
                          "a clean verdict is unreachable this run"}
    if unclassified_exact:
        return {"axis": "UNRESOLVED_INCOMPLETE_SEARCH",
                "detail": f"{len(unclassified_exact)} exact identifier+value candidate(s) "
                          "await human classification; not clean until classified"}
    return {"axis": "NO_PRIOR_CLAIM_FOUND_PRIORITY_UNCERTAIN",
            "detail": "no prior claim was found in the sources searched; "
                      "priority remains uncertain"}


def safe_wording(claim, prior, checker, headline, not_checked) -> list:
    lines = []
    if prior["axis"] == "PRIOR_CLAIM_FOUND":
        lines.append("Say: this was already claimed earlier (see receipts); "
                     "at most an independent reproduction. Credit the prior claim.")
    elif prior["axis"] == "NO_PRIOR_CLAIM_FOUND_PRIORITY_UNCERTAIN":
        lines.append("Say: no prior claim was found in the sources searched; "
                     "priority remains uncertain. Do not say first, novel, or new.")
    else:
        lines.append("Say: prior-art status is unresolved; do not announce "
                     "until the incomplete search/classification is finished.")
    if checker["axis"].startswith("CHECKER_PASSED_BUT"):
        lines.append("Say: the checker reran successfully; whether it checks "
                     "exactly this statement has not been human-confirmed.")
    elif checker["axis"] == "CHECKER_PASSED_EXACT_OUTPUT":
        lines.append("Say: the checker reran and produced the expected output; "
                     "statement alignment was human-attested.")
    elif checker["axis"] == "CHECKER_FAILED":
        lines.append("Say: the checker did not pass on rerun; do not claim verification.")
    if headline["axis"] == "HEADLINE_OVERSTATED_VS_SOURCE":
        lines.append("Say: the headline is stronger than the source's own "
                     "wording; quote the source's caveats, not the headline.")
    for c in claim.scope_caveats:
        lines.append(f"Scope caveat that must travel with the claim: {c}")
    if not_checked:
        lines.append("Not checked: " + "; ".join(not_checked))
    return lines


NOT_CHECKED_ALWAYS = [
    "private repositories and off-index work (chats, posts, blogs)",
    "whether neighbouring or general results imply this value (human judgement)",
    "proof correctness beyond any checker rerun reported above",
    "GitHub code search (requires authentication) unless listed as run",
    "commit diffs (commit search covers messages only)",
]


def run_gate(claim: Claim, transport=http_get, strict=False,
             pause=1.0, run_checker_cmd=True) -> dict:
    queries = build_queries(claim)
    src = Sources(claim, transport=transport, pause=pause)
    src.github_repositories(queries["github_repositories"])
    src.github_commits(queries["github_commits"])
    src.github_code()
    src.gitlab_projects(queries["gitlab_projects"])
    src.oeis(queries["oeis"])
    src.arxiv(queries["arxiv"])
    src.zenodo(queries["zenodo"])
    src.crossref(queries["crossref"])
    if claim.primary_repos:
        src.primary_repos(claim.primary_repos)
    apply_classifications(claim, src.hits)
    prior = prior_art_axis(claim, src.results, src.hits, strict=strict)
    checker = run_checker(claim) if run_checker_cmd else {
        "axis": "CHECKER_NOT_RUN", "detail": "disabled for this run"}
    headline = check_headline(claim, transport=transport)
    not_checked = list(NOT_CHECKED_ALWAYS)
    for r in src.results:
        if r.status != "ok":
            not_checked.append(f"{r.name}: {r.status} {r.error or r.note}".strip())
    return {
        "tool": "gate", "version": "0.1.0",
        "searched_at_utc": datetime.now(timezone.utc).isoformat(),
        "claim": asdict(claim),
        "axes": {"prior_art": prior, "checker": checker, "headline": headline},
        "sources": [asdict(r) for r in src.results],
        "hits": [asdict(h) for h in src.hits],
        "not_checked": not_checked,
        "safe_wording": safe_wording(claim, prior, checker, headline, not_checked),
        "warning": "Receipts are a snapshot. Re-run the gate the same day "
                   "before any public claim.",
    }
