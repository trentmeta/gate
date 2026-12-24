# gate — a post-claim referee for mathematical claims

AI swarms now produce mathematical claims faster than anyone can check
them. The failure mode is rarely the arithmetic; it is announcing
"first" when someone claimed it months earlier in a commit message, a
repository README, or an OEIS comment — or repeating a headline that is
stronger than the source's own wording.

`gate` is the check you run **after** you have a claim and **before**
you announce it. It is not a solver and it does not prove anything.

## What it does

Given a claim file (statement, claim date, exact identifiers and
values, search terms, optional checker command, optional headline +
source repository), it:

1. Searches for prior claims across GitHub repositories, GitHub
   **commit messages** (a mandatory separate pass — claims hide there),
   GitLab, OEIS, arXiv, Zenodo, and Crossref, plus direct reads of
   primary authors' repository READMEs.
2. Reruns your checker command and compares its output against the
   exact expected output you specify (exit code 0 alone proves little).
3. Compares a headline against the source repository's own caveats.
4. Prints a plain verdict with receipts: every query, source status,
   candidate hit with date and matched identifiers/values, safe
   wording, and an explicit list of what was **not** checked.

## The verdict is three independent axes

- **Prior art:** `PRIOR_CLAIM_FOUND` /
  `NO_PRIOR_CLAIM_FOUND_PRIORITY_UNCERTAIN` /
  `UNRESOLVED_INCOMPLETE_SEARCH`
- **Checker:** `CHECKER_PASSED_EXACT_OUTPUT` /
  `CHECKER_PASSED_BUT_ALIGNMENT_UNCONFIRMED` / `CHECKER_FAILED` /
  `CHECKER_NOT_RUN`
- **Headline:** `HEADLINE_MATCHES_SOURCE` /
  `HEADLINE_OVERSTATED_VS_SOURCE` / `HEADLINE_FLAGGED_NEEDS_HUMAN` /
  `HEADLINE_NOT_CHECKED`

Rules that keep it honest:

- A search hit is a **candidate**, not a prior claim. Only a
  human-confirmed relation (`EXACT_PRIOR`, `IMPLIES_CLAIM`,
  `RELATED_BUT_DIFFERENT`, `LATER_THAN_CLAIM`, `OWN_WORK`) moves the
  verdict. Unclassified exact identifier+value candidates block a
  clean verdict.
- Incomplete required searches fail closed: a rate limit, an error,
  `incomplete_results`, or truncated pagination yields
  `UNRESOLVED_INCOMPLETE_SEARCH`, never "clean".
- The clean verdict never says first, novel, or new. It says: no prior
  claim was found in the sources searched; priority remains uncertain.
- Receipts are a snapshot. Re-run the gate the same day before any
  public claim.

## Quick start

Python 3.10+, standard library only. No installation, no API keys.

```bash
python3 -m gate check examples/claim.example.json --out receipt.md
python3 -m gate demo a263107     # already claimed earlier: PRIOR_CLAIM_FOUND
python3 -m gate demo schur       # no prior claim found; priority uncertain
python3 -m gate demo crypto-notes  # headline overstated vs source caveats
python3 -m unittest discover -s tests   # offline tests, mocked APIs
```

The demos run against live sources and exit non-zero if the verdict
does not match the expected one.

## Claim file format

See `examples/claim.example.json`. Key fields: `statement`,
`claim_date`, `identifiers` (e.g. `["A263107"]`), `values` (exact
values, formatting variants are generated), `terms`/`synonyms`,
`own_repos` (exact `owner/repo`, listed as excluded, never silently
dropped), `primary_repos` (READMEs read directly), `checker`
(`command`, `expected_substrings`, `alignment_attested`), `headline` +
`source_repo`, `classifications` (your human relation judgements with
rationales), and `scope_caveats` (qualifiers that must travel with the
claim everywhere it is restated).

Warning: the checker command is arbitrary code execution by design.
Only run checker commands you wrote or have read. Never run a checker
command taken from a repository you are auditing without reading it
first.

## Limitations (read these)

- GitHub code search requires authentication and is **not run** in
  this mode; it is listed under "not checked" on every receipt
  (`--strict` makes its absence fail the gate).
- Commit search covers commit **messages**, not diffs. A claim in a
  diff under a vague message is invisible to the API.
- Repository search indexes names/descriptions, not README contents;
  that is why primary-repo READMEs are read directly — but only for
  repositories you name.
- arXiv/Zenodo/Crossref search is metadata-level, not full text.
  OEIS can be stale; absence there proves nothing.
- Private repositories, chats, posts, blogs, and off-index work are
  not searched. Whether a neighbouring or general result *implies*
  your value is a human judgement the tool surfaces candidates for
  but does not make.
- Dates are the earliest public timestamps each API exposes; commit
  committer dates are forgeable. Same-day hits are treated as
  uncertain, never auto-decided.
- A checker passing does not prove the checker checks your statement.
  Until a human attests alignment, the axis says so.

## Related tools

ProofWeave Core (Chih-Kai-Wang/proofweave-math-lab) checks
author-supplied Lean targets and keeps formal certification separate
from human statement-alignment; it explicitly does not search prior
art or determine novelty. swarms-proofs (gakonst/swarms-proofs)
verifies swarm-written Lean proofs against frozen statements with
axiom auditing and published check receipts; it does not assess
novelty. This tool covers the complementary gap — prior-claim search,
checker rerun, and headline-vs-source comparison — and does not
certify proofs. Its checker axis is weaker than both neighbours' Lean
machinery, on purpose: it is a referee, not a prover.

## License

MIT. Prepared with AI assistance.
