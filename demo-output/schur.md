# Gate receipt: Ahmed-Schaal Schur families (4,8), (5,6), (4,9), (5,7)

- Claim: S(3;4,8,u)=23u-1 (u>=8), S(3;5,6,u)=23u-1 (u>=6), S(3;4,9,u)=26u-1 (u>=9), S(3;5,7,u)=27u-1 (u>=7)
- Claim date: 2026-12-22
- Searched at (UTC): 2026-12-24T21:18:06.564673+00:00
- Receipts are a snapshot. Re-run the gate the same day before any public claim.

## Verdict (three independent axes)

- Prior art: **NO_PRIOR_CLAIM_FOUND_PRIORITY_UNCERTAIN** — no prior claim was found in the sources searched; priority remains uncertain
- Checker: **CHECKER_NOT_RUN** — no checker command provided
- Headline: **HEADLINE_NOT_CHECKED** — no headline/source repo provided

## Safe wording

- Say: no prior claim was found in the sources searched; priority remains uncertain. Do not say first, novel, or new.
- Scope caveat that must travel with the claim: four families only; the general Ahmed-Schaal conjecture is not proved
- Scope caveat that must travel with the claim: priority uncertain; do not say first
- Not checked: private repositories and off-index work (chats, posts, blogs); whether neighbouring or general results imply this value (human judgement); proof correctness beyond any checker rerun reported above; GitHub code search (requires authentication) unless listed as run; commit diffs (commit search covers messages only); github_code: not_run requires authentication; not run in this mode

## Sources searched

| Source | Status | Queries | Total | Inspected | Notes |
|---|---|---|---|---|---|
| github_repositories | ok | 4 | 7 | 4 | repository names/descriptions only; README contents not indexed here |
| github_commits | ok | 4 | 70 | 67 | commit messages only; commit diffs are NOT searched by this API |
| github_code | not_run | 0 | — | 0 | requires authentication; not run in this mode |
| gitlab_projects | ok | 1 | — | 0 | gitlab.com only; other GitLab instances not searched |
| oeis | ok | 1 | — | 0 | OEIS can be stale; absence here is not evidence a value is open |
| arxiv | ok | 1 | — | 0 | title/abstract/metadata search, not full text |
| zenodo | ok | 1 | — | 10 |  |
| crossref | ok | 1 | — | 10 | published-paper metadata; relevance ranking is loose, hits are candidates |
| primary_repo_readmes | ok | 3 | — | 3 |  |

- github_repositories queries: `Ahmed Schaal Schur`; `"23u-1" schur`; `"26u-1" schur`; `"27u-1" schur`
- github_commits queries: `Ahmed Schaal Schur`; `"23u-1"`; `"26u-1"`; `"27u-1"`
- gitlab_projects queries: `Ahmed Schaal Schur`
- oeis queries: `Ahmed Schaal Schur`
- arxiv queries: `Ahmed Schaal Schur`
- zenodo queries: `Ahmed Schaal Schur`
- crossref queries: `Ahmed Schaal Schur`
- primary_repo_readmes queries: `jerryj6/book-ramsey-schur`; `mjbommar/axeyum`; `mathdiscoveries/stable-schur`

## Candidate hits (a hit is a candidate, not a prior claim)

- [github_repositories] trentmeta/schur-family-4-9
  - https://github.com/trentmeta/schur-family-4-9
  - date: 2026-12-23T15:20:25Z (repository created)
  - matched: value:26u-1
  - relation: OWN_WORK
  - excluded: claimant's own repository (listed, not counted)
  - snippet: Ahmed–Schaal Schur family (4,9): S(3;4,9,u)=26u−1 (u≥9), with SAT certificates and reproduction code. Prepared with AI assistance.
- [github_repositories] trentmeta/schur-family-5-7
  - https://github.com/trentmeta/schur-family-5-7
  - date: 2026-12-23T15:25:27Z (repository created)
  - matched: value:27u-1
  - relation: OWN_WORK
  - excluded: claimant's own repository (listed, not counted)
  - snippet: Ahmed–Schaal Schur family (5,7): S(3;5,7,u)=27u−1 (u≥7), with SAT certificates and reproduction code. Prepared with AI assistance.
- [github_repositories] jerryj6/book-ramsey-schur
  - https://github.com/jerryj6/book-ramsey-schur
  - date: 2026-10-20T21:45:04Z (repository created)
  - matched: nothing exact
  - relation: RELATED_BUT_DIFFERENT — Human-confirmed neighbouring work: Ahmed-Schaal families (4,4),(4,5),(4,6),(5,5); does not claim (4,8), (5,6), (4,9) or (5,7).
  - snippet: Computer-assisted proofs of R(B4,B7)=22, R(B4,B9)=27, and the Ahmed–Schaal Conjecture — Lean 4 formalizations + externally verifiable SAT certificates (50GB on Zenodo)
- [github_repositories] trentmeta/schur-families-4-8-5-6
  - https://github.com/trentmeta/schur-families-4-8-5-6
  - date: 2026-12-22T22:51:52Z (repository created)
  - matched: value:23u-1
  - relation: OWN_WORK
  - excluded: claimant's own repository (listed, not counted)
  - snippet: Ahmed–Schaal Schur families (4,8) and (5,6): S(3;4,8,u)=23u−1 (u≥8) and S(3;5,6,u)=23u−1 (u≥6), with SAT certificates and reproduction code. Prepared with AI assistance.
- [github_commits] trentmeta/schur-family-5-7: Add Ahmed-Schaal Schur family (5,7) exact value with certificates
  - https://github.com/trentmeta/schur-family-5-7/commit/da96606a88936b86ac28ea5c5b5ccde9abdbf881
  - date: 2026-12-23T09:29:12.000-06:00 (commit committer date (forgeable; push date not exposed))
  - matched: identifier:Ahmed-Schaal
  - relation: OWN_WORK
  - excluded: claimant's own repository (listed, not counted)
  - snippet: Add Ahmed-Schaal Schur family (5,7) exact value with certificates
- [github_commits] trentmeta/schur-family-5-7: Add Ahmed-Schaal Schur family (5,7) exact value with certificates
  - https://github.com/trentmeta/schur-family-5-7/commit/82cbc2887bfcef84cfa476e1dc9a6df78cc57c41
  - date: 2026-12-23T09:28:53.000-06:00 (commit committer date (forgeable; push date not exposed))
  - matched: identifier:Ahmed-Schaal
  - relation: OWN_WORK
  - excluded: claimant's own repository (listed, not counted)
  - snippet: Add Ahmed-Schaal Schur family (5,7) exact value with certificates
- [github_commits] trentmeta/schur-family-5-7: Add Ahmed-Schaal Schur family (5,7) exact value with certificates
  - https://github.com/trentmeta/schur-family-5-7/commit/cef947f2bbf4c15fe30eb0aa56f3d80c7e205ef6
  - date: 2026-12-23T09:28:35.000-06:00 (commit committer date (forgeable; push date not exposed))
  - matched: identifier:Ahmed-Schaal
  - relation: OWN_WORK
  - excluded: claimant's own repository (listed, not counted)
  - snippet: Add Ahmed-Schaal Schur family (5,7) exact value with certificates
- [github_commits] trentmeta/schur-family-5-7: Add Ahmed-Schaal Schur family (5,7) exact value with certificates
  - https://github.com/trentmeta/schur-family-5-7/commit/3afa0b4d3e085cbb158b546a552bdb31ac7e86b7
  - date: 2026-12-23T09:28:07.000-06:00 (commit committer date (forgeable; push date not exposed))
  - matched: identifier:Ahmed-Schaal
  - relation: OWN_WORK
  - excluded: claimant's own repository (listed, not counted)
  - snippet: Add Ahmed-Schaal Schur family (5,7) exact value with certificates
- [github_commits] trentmeta/schur-family-5-7: Add Ahmed-Schaal Schur family (5,7) exact value with certificates
  - https://github.com/trentmeta/schur-family-5-7/commit/0d3708239620cd3988883c6067acb64fbcc6c40a
  - date: 2026-12-23T09:27:24.000-06:00 (commit committer date (forgeable; push date not exposed))
  - matched: identifier:Ahmed-Schaal
  - relation: OWN_WORK
  - excluded: claimant's own repository (listed, not counted)
  - snippet: Add Ahmed-Schaal Schur family (5,7) exact value with certificates
- [github_commits] trentmeta/schur-family-5-7: Add Ahmed-Schaal Schur family (5,7) exact value with certificates
  - https://github.com/trentmeta/schur-family-5-7/commit/66518d68bd3dfe1c0bf5df904b953eb37dcde18d
  - date: 2026-12-23T09:26:41.000-06:00 (commit committer date (forgeable; push date not exposed))
  - matched: identifier:Ahmed-Schaal
  - relation: OWN_WORK
  - excluded: claimant's own repository (listed, not counted)
  - snippet: Add Ahmed-Schaal Schur family (5,7) exact value with certificates
- [github_commits] trentmeta/schur-family-4-9: Add Ahmed-Schaal Schur family (4,9) exact value with certificates
  - https://github.com/trentmeta/schur-family-4-9/commit/3c902daaf9d9163712f9fa3fb3fb679f47d17f00
  - date: 2026-12-23T09:24:10.000-06:00 (commit committer date (forgeable; push date not exposed))
  - matched: identifier:Ahmed-Schaal
  - relation: OWN_WORK
  - excluded: claimant's own repository (listed, not counted)
  - snippet: Add Ahmed-Schaal Schur family (4,9) exact value with certificates
- [github_commits] trentmeta/schur-family-4-9: Add Ahmed-Schaal Schur family (4,9) exact value with certificates
  - https://github.com/trentmeta/schur-family-4-9/commit/69d0698193f73360fde5534cf02fb39a0e02fa8e
  - date: 2026-12-23T09:23:42.000-06:00 (commit committer date (forgeable; push date not exposed))
  - matched: identifier:Ahmed-Schaal
  - relation: OWN_WORK
  - excluded: claimant's own repository (listed, not counted)
  - snippet: Add Ahmed-Schaal Schur family (4,9) exact value with certificates
- [github_commits] trentmeta/schur-family-4-9: Add Ahmed-Schaal Schur family (4,9) exact value with certificates
  - https://github.com/trentmeta/schur-family-4-9/commit/690cb83d7764fe9da501196931a6372c71e16e1c
  - date: 2026-12-23T09:23:19.000-06:00 (commit committer date (forgeable; push date not exposed))
  - matched: identifier:Ahmed-Schaal
  - relation: OWN_WORK
  - excluded: claimant's own repository (listed, not counted)
  - snippet: Add Ahmed-Schaal Schur family (4,9) exact value with certificates
- [github_commits] trentmeta/schur-family-4-9: Add Ahmed-Schaal Schur family (4,9) exact value with certificates
  - https://github.com/trentmeta/schur-family-4-9/commit/84871aba7a0031f61267483192de75a2fc2add30
  - date: 2026-12-23T09:22:57.000-06:00 (commit committer date (forgeable; push date not exposed))
  - matched: identifier:Ahmed-Schaal
  - relation: OWN_WORK
  - excluded: claimant's own repository (listed, not counted)
  - snippet: Add Ahmed-Schaal Schur family (4,9) exact value with certificates
- [github_commits] trentmeta/schur-family-4-9: Add Ahmed-Schaal Schur family (4,9) exact value with certificates
  - https://github.com/trentmeta/schur-family-4-9/commit/8fa3e45a29c3ce4d30ea3915d85d352438bac504
  - date: 2026-12-23T09:22:31.000-06:00 (commit committer date (forgeable; push date not exposed))
  - matched: identifier:Ahmed-Schaal
  - relation: OWN_WORK
  - excluded: claimant's own repository (listed, not counted)
  - snippet: Add Ahmed-Schaal Schur family (4,9) exact value with certificates
- [github_commits] trentmeta/schur-family-4-9: Add Ahmed-Schaal Schur family (4,9) exact value with certificates
  - https://github.com/trentmeta/schur-family-4-9/commit/7a8cea406c9f050dddef83580ff0e8848a98cb52
  - date: 2026-12-23T09:21:47.000-06:00 (commit committer date (forgeable; push date not exposed))
  - matched: identifier:Ahmed-Schaal
  - relation: OWN_WORK
  - excluded: claimant's own repository (listed, not counted)
  - snippet: Add Ahmed-Schaal Schur family (4,9) exact value with certificates
- [github_commits] trentmeta/schur-families-4-8-5-6: Add Ahmed-Schaal Schur families (4,8) and (5,6) exact values with certificates
  - https://github.com/trentmeta/schur-families-4-8-5-6/commit/1b271bfae3b8e8b05b4eadbd5f10fb68a576aaaa
  - date: 2026-12-22T17:11:28.000-06:00 (commit committer date (forgeable; push date not exposed))
  - matched: identifier:Ahmed-Schaal
  - relation: OWN_WORK
  - excluded: claimant's own repository (listed, not counted)
  - snippet: Add Ahmed-Schaal Schur families (4,8) and (5,6) exact values with certificates

Prepared with AI assistance.
- [github_commits] trentmeta/schur-families-4-8-5-6: Add Ahmed-Schaal Schur families (4,8) and (5,6) exact values with certificates
  - https://github.com/trentmeta/schur-families-4-8-5-6/commit/8f1c7dc3648a870f6ae7867e3cd275ba07a7df4e
  - date: 2026-12-22T16:55:55.000-06:00 (commit committer date (forgeable; push date not exposed))
  - matched: identifier:Ahmed-Schaal
  - relation: OWN_WORK
  - excluded: claimant's own repository (listed, not counted)
  - snippet: Add Ahmed-Schaal Schur families (4,8) and (5,6) exact values with certificates

Prepared with AI assistance.
- [github_commits] trentmeta/schur-families-4-8-5-6: Add Ahmed-Schaal Schur families (4,8) and (5,6) exact values with certificates
  - https://github.com/trentmeta/schur-families-4-8-5-6/commit/00d70e69a2ee5349cf5adf28b6b136fde5612143
  - date: 2026-12-22T16:55:28.000-06:00 (commit committer date (forgeable; push date not exposed))
  - matched: identifier:Ahmed-Schaal
  - relation: OWN_WORK
  - excluded: claimant's own repository (listed, not counted)
  - snippet: Add Ahmed-Schaal Schur families (4,8) and (5,6) exact values with certificates

Prepared with AI assistance.
- [github_commits] trentmeta/schur-families-4-8-5-6: Add Ahmed-Schaal Schur families (4,8) and (5,6) exact values with certificates
  - https://github.com/trentmeta/schur-families-4-8-5-6/commit/47ab7b5e6868616f0cee372592637d3ec360c4ea
  - date: 2026-12-22T16:54:57.000-06:00 (commit committer date (forgeable; push date not exposed))
  - matched: identifier:Ahmed-Schaal
  - relation: OWN_WORK
  - excluded: claimant's own repository (listed, not counted)
  - snippet: Add Ahmed-Schaal Schur families (4,8) and (5,6) exact values with certificates

Prepared with AI assistance.
- [github_commits] trentmeta/schur-families-4-8-5-6: Add Ahmed-Schaal Schur families (4,8) and (5,6) exact values with certificates
  - https://github.com/trentmeta/schur-families-4-8-5-6/commit/6841af7bb87c08068ea32048fce5fc7a13de3521
  - date: 2026-12-22T16:54:18.000-06:00 (commit committer date (forgeable; push date not exposed))
  - matched: identifier:Ahmed-Schaal
  - relation: OWN_WORK
  - excluded: claimant's own repository (listed, not counted)
  - snippet: Add Ahmed-Schaal Schur families (4,8) and (5,6) exact values with certificates

Prepared with AI assistance.
- [github_commits] trentmeta/schur-families-4-8-5-6: Add Ahmed-Schaal Schur families (4,8) and (5,6) exact values with certificates
  - https://github.com/trentmeta/schur-families-4-8-5-6/commit/bed7f8d3cb831e53c1bbad81eade4473a7ef03b5
  - date: 2026-12-22T16:53:36.000-06:00 (commit committer date (forgeable; push date not exposed))
  - matched: identifier:Ahmed-Schaal
  - relation: OWN_WORK
  - excluded: claimant's own repository (listed, not counted)
  - snippet: Add Ahmed-Schaal Schur families (4,8) and (5,6) exact values with certificates

Prepared with AI assistance.
- [github_commits] farev/Matematica: Merge Generalized Schur numbers session (claude/kind-bohr-1n3ius)
  - https://github.com/farev/Matematica/commit/821b567d0a9620e2a4558e036749fac89409b0a4
  - date: 2026-08-07T15:41:45.000-07:00 (commit committer date (forgeable; push date not exposed))
  - matched: identifier:Ahmed-Schaal, term:generalized Schur numbers
  - relation: unclassified (suggested: RELATED_BUT_DIFFERENT)
  - snippet: Merge Generalized Schur numbers session (claude/kind-bohr-1n3ius)

Eleven new certified S(3;s,t,u) values, four confirming open instances
of Ahmed-Schaal Conjecture 2.1, seven in the formula-less s=3 family;
new Conjecture A predicted u=10,
- [github_commits] farev/Matematica: Generalized Schur: extremal-coloring enumeration, 10/10 count matches vs paper
  - https://github.com/farev/Matematica/commit/fdfbc5dd701af35e3fe6a7f1054f31ff0188fa99
  - date: 2026-08-07T19:12:59.000Z (commit committer date (forgeable; push date not exposed))
  - matched: identifier:Ahmed-Schaal
  - relation: unclassified (suggested: RELATED_BUT_DIFFERENT)
  - snippet: Generalized Schur: extremal-coloring enumeration, 10/10 count matches vs paper

--enum mode (exactly-one encoding + model enumeration) reproduces every
enumeration count in Ahmed-Schaal Theorems 2.1-2.10: 18, 54, 162, 846, 8,
1, 112, 96, 35
- [github_commits] farev/Matematica: Generalized Schur: certified SAT pipeline, published-value table from primary source
  - https://github.com/farev/Matematica/commit/c97a8c482368bba62a327fac362fe51f05b96acd
  - date: 2026-08-07T12:03:20.000Z (commit committer date (forgeable; push date not exposed))
  - matched: term:generalized Schur numbers
  - relation: unclassified (suggested: RELATED_BUT_DIFFERENT)
  - snippet: Generalized Schur: certified SAT pipeline, published-value table from primary source

Encoder for off-diagonal generalized Schur numbers S(k;t_0..t_{k-1})
(per-color equations L(t_i), deduped support-set clauses, cross-validated
against bru
- [github_commits] RyGuy108/conjecture-lab: generalized_schur_four_colour: new problem, S(4;3,3,4,4) = 101 and S(4;3,4,4,4) = 135 by SAT, new lower bounds for (3,3,
  - https://github.com/RyGuy108/conjecture-lab/commit/d1d8b755d439325cbe135841e23d14b8064dd334
  - date: 2026-12-17T07:17:37.000Z (commit committer date (forgeable; push date not exposed))
  - matched: nothing exact
  - relation: unclassified (suggested: UNCERTAIN_NEEDS_HUMAN)
  - snippet: generalized_schur_four_colour: new problem, S(4;3,3,4,4) = 101 and S(4;3,4,4,4) = 135 by SAT, new lower bounds for (3,3,3,6), (3,3,4,5)

Good colourings checked by verify.py: S(4;3,3,3,6) >= 137, S(4;3,3,4,4) >= 101,
S(4;3,3,4,5) >= 143, S(
- [github_commits] mjbommar/axeyum: claims: sixteen off-diagonal Schur values -- eleven new, five reproducing an April 2026 table
  - https://github.com/mjbommar/axeyum/commit/a0c247a382b0ba24879150902187a636694467e6
  - date: 2026-08-13T21:05:11.000-04:00 (commit committer date (forgeable; push date not exposed))
  - matched: nothing exact
  - relation: RELATED_BUT_DIFFERENT — Human-confirmed neighbouring finite Schur values (2026-08-14 commit); no infinite families (4,8)/(5,6)/(4,9)/(5,7).
  - snippet: claims: sixteen off-diagonal Schur values -- eleven new, five reproducing an April 2026 table

Extends the family from eight claims to sixteen and, more importantly,
corrects the novelty classification. arXiv:2604.11030 (Song and Mao, 13
Ap
- [github_commits] mjbommar/axeyum: feat(search): off-diagonal generalized Schur numbers S(r; k_1..k_r)
  - https://github.com/mjbommar/axeyum/commit/c0403d000a4837a260e0b130de6e714efc683beb
  - date: 2026-08-13T20:30:02.000-04:00 (commit committer date (forgeable; push date not exposed))
  - matched: identifier:Ahmed-Schaal, term:generalized Schur numbers
  - relation: RELATED_BUT_DIFFERENT — Human-confirmed neighbouring finite Schur values (2026-08-14 commit); no infinite families (4,8)/(5,6)/(4,9)/(5,7).
  - snippet: feat(search): off-diagonal generalized Schur numbers S(r; k_1..k_r)

Adds the first colour-DEPENDENT instance family: colour c forbids
monochromatic solutions of L(k_c): x_1 + ... + x_{k_c - 1} = x_{k_c}.
This is what the Ahmed-Schaal conje
- [github_commits] mjbommar/axeyum: claims: eight NEW generalized off-diagonal Schur numbers, and a checker that understands them
  - https://github.com/mjbommar/axeyum/commit/9044d35d5ed4bbb9f278d9f7a4be85db92beab39
  - date: 2026-08-13T20:42:38.000-04:00 (commit committer date (forgeable; push date not exposed))
  - matched: term:off-diagonal Schur numbers
  - relation: RELATED_BUT_DIFFERENT — Human-confirmed neighbouring finite Schur values (2026-08-14 commit); no infinite families (4,8)/(5,6)/(4,9)/(5,7).
  - snippet: claims: eight NEW generalized off-diagonal Schur numbers, and a checker that understands them

S(3;s,t,u) is the least N such that every 3-colouring of [1,N] has
x_1+...+x_{s-1}=x_s monochromatic in colour 1, or the L(t) equation in
colour 
- [github_commits] ruyisdk/riscv-gcc: libstdc++: Fix condition for stopping lazy zone expansion [PR116110]
  - https://github.com/ruyisdk/riscv-gcc/commit/63e144c9b6902d3e7694f206a49a8745ec0728cf
  - date: 2026-07-23T08:21:37.000+02:00 (commit committer date (forgeable; push date not exposed))
  - matched: nothing exact
  - relation: unclassified (suggested: UNCERTAIN_NEEDS_HUMAN)
  - snippet: libstdc++: Fix condition for stopping lazy zone expansion [PR116110]

At indicated by the pre-existing comment, the lazy zone expansion can be
only resumed from STD (save == 0) zone. However, the current condition
for stopping on DST (save 
- [github_commits] fluffy-linux/gcc: libstdc++: Fix condition for stopping lazy zone expansion [PR116110]
  - https://github.com/fluffy-linux/gcc/commit/63e144c9b6902d3e7694f206a49a8745ec0728cf
  - date: 2026-07-23T08:21:37.000+02:00 (commit committer date (forgeable; push date not exposed))
  - matched: nothing exact
  - relation: unclassified (suggested: UNCERTAIN_NEEDS_HUMAN)
  - snippet: libstdc++: Fix condition for stopping lazy zone expansion [PR116110]

At indicated by the pre-existing comment, the lazy zone expansion can be
only resumed from STD (save == 0) zone. However, the current condition
for stopping on DST (save 
- [github_commits] jakitliang/gcc: libstdc++: Fix condition for stopping lazy zone expansion [PR116110]
  - https://github.com/jakitliang/gcc/commit/57a09e2f362ab8a8be84250fd4266b333a74b977
  - date: 2026-07-20T07:03:31.000+02:00 (commit committer date (forgeable; push date not exposed))
  - matched: nothing exact
  - relation: unclassified (suggested: UNCERTAIN_NEEDS_HUMAN)
  - snippet: libstdc++: Fix condition for stopping lazy zone expansion [PR116110]

At indicated by the pre-existing comment, the lazy zone expansion can be
only resumed from STD (save == 0) zone. However, the current condition
for stopping on DST (save 
- [github_commits] ps2build/gcc: libstdc++: Fix condition for stopping lazy zone expansion [PR116110]
  - https://github.com/ps2build/gcc/commit/a3b110420ad422270974f2d42a019c88d389669e
  - date: 2026-07-31T08:11:46.000+02:00 (commit committer date (forgeable; push date not exposed))
  - matched: nothing exact
  - relation: unclassified (suggested: UNCERTAIN_NEEDS_HUMAN)
  - snippet: libstdc++: Fix condition for stopping lazy zone expansion [PR116110]

At indicated by the pre-existing comment, the lazy zone expansion can be
only resumed from STD (save == 0) zone. However, the current condition
for stopping on DST (save 
- [github_commits] rodgert/gcc: libstdc++: Fix condition for stopping lazy zone expansion [PR116110]
  - https://github.com/rodgert/gcc/commit/57a09e2f362ab8a8be84250fd4266b333a74b977
  - date: 2026-07-20T07:03:31.000+02:00 (commit committer date (forgeable; push date not exposed))
  - matched: nothing exact
  - relation: unclassified (suggested: UNCERTAIN_NEEDS_HUMAN)
  - snippet: libstdc++: Fix condition for stopping lazy zone expansion [PR116110]

At indicated by the pre-existing comment, the lazy zone expansion can be
only resumed from STD (save == 0) zone. However, the current condition
for stopping on DST (save 
- [github_commits] andrastantos/brew-gcc: libstdc++: Fix condition for stopping lazy zone expansion [PR116110]
  - https://github.com/andrastantos/brew-gcc/commit/57a09e2f362ab8a8be84250fd4266b333a74b977
  - date: 2026-07-20T07:03:31.000+02:00 (commit committer date (forgeable; push date not exposed))
  - matched: nothing exact
  - relation: unclassified (suggested: UNCERTAIN_NEEDS_HUMAN)
  - snippet: libstdc++: Fix condition for stopping lazy zone expansion [PR116110]

At indicated by the pre-existing comment, the lazy zone expansion can be
only resumed from STD (save == 0) zone. However, the current condition
for stopping on DST (save 
- [github_commits] andrastantos/tdm-gcc: libstdc++: Fix condition for stopping lazy zone expansion [PR116110]
  - https://github.com/andrastantos/tdm-gcc/commit/57a09e2f362ab8a8be84250fd4266b333a74b977
  - date: 2026-07-20T07:03:31.000+02:00 (commit committer date (forgeable; push date not exposed))
  - matched: nothing exact
  - relation: unclassified (suggested: UNCERTAIN_NEEDS_HUMAN)
  - snippet: libstdc++: Fix condition for stopping lazy zone expansion [PR116110]

At indicated by the pre-existing comment, the lazy zone expansion can be
only resumed from STD (save == 0) zone. However, the current condition
for stopping on DST (save 
- [github_commits] fpetrot/riscv-gcc: libstdc++: Fix condition for stopping lazy zone expansion [PR116110]
  - https://github.com/fpetrot/riscv-gcc/commit/57a09e2f362ab8a8be84250fd4266b333a74b977
  - date: 2026-07-20T07:03:31.000+02:00 (commit committer date (forgeable; push date not exposed))
  - matched: nothing exact
  - relation: unclassified (suggested: UNCERTAIN_NEEDS_HUMAN)
  - snippet: libstdc++: Fix condition for stopping lazy zone expansion [PR116110]

At indicated by the pre-existing comment, the lazy zone expansion can be
only resumed from STD (save == 0) zone. However, the current condition
for stopping on DST (save 
- [github_commits] cygapiss/gcc: libstdc++: Fix condition for stopping lazy zone expansion [PR116110]
  - https://github.com/cygapiss/gcc/commit/57a09e2f362ab8a8be84250fd4266b333a74b977
  - date: 2026-07-20T07:03:31.000+02:00 (commit committer date (forgeable; push date not exposed))
  - matched: nothing exact
  - relation: unclassified (suggested: UNCERTAIN_NEEDS_HUMAN)
  - snippet: libstdc++: Fix condition for stopping lazy zone expansion [PR116110]

At indicated by the pre-existing comment, the lazy zone expansion can be
only resumed from STD (save == 0) zone. However, the current condition
for stopping on DST (save 
- [github_commits] iains/gcc-darwin-arm64: libstdc++: Fix condition for stopping lazy zone expansion [PR116110]
  - https://github.com/iains/gcc-darwin-arm64/commit/57a09e2f362ab8a8be84250fd4266b333a74b977
  - date: 2026-07-20T07:03:31.000+02:00 (commit committer date (forgeable; push date not exposed))
  - matched: nothing exact
  - relation: unclassified (suggested: UNCERTAIN_NEEDS_HUMAN)
  - snippet: libstdc++: Fix condition for stopping lazy zone expansion [PR116110]

At indicated by the pre-existing comment, the lazy zone expansion can be
only resumed from STD (save == 0) zone. However, the current condition
for stopping on DST (save 
- [github_commits] MIPS/gcc: libstdc++: Fix condition for stopping lazy zone expansion [PR116110]
  - https://github.com/MIPS/gcc/commit/57a09e2f362ab8a8be84250fd4266b333a74b977
  - date: 2026-07-20T07:03:31.000+02:00 (commit committer date (forgeable; push date not exposed))
  - matched: nothing exact
  - relation: unclassified (suggested: UNCERTAIN_NEEDS_HUMAN)
  - snippet: libstdc++: Fix condition for stopping lazy zone expansion [PR116110]

At indicated by the pre-existing comment, the lazy zone expansion can be
only resumed from STD (save == 0) zone. However, the current condition
for stopping on DST (save 
- [github_commits] eebssk1/m_gcc: libstdc++: Fix condition for stopping lazy zone expansion [PR116110]
  - https://github.com/eebssk1/m_gcc/commit/63e144c9b6902d3e7694f206a49a8745ec0728cf
  - date: 2026-07-23T08:21:37.000+02:00 (commit committer date (forgeable; push date not exposed))
  - matched: nothing exact
  - relation: unclassified (suggested: UNCERTAIN_NEEDS_HUMAN)
  - snippet: libstdc++: Fix condition for stopping lazy zone expansion [PR116110]

At indicated by the pre-existing comment, the lazy zone expansion can be
only resumed from STD (save == 0) zone. However, the current condition
for stopping on DST (save 
- [github_commits] systems-vault/gnu-gcc-mirror: libstdc++: Fix condition for stopping lazy zone expansion [PR116110]
  - https://github.com/systems-vault/gnu-gcc-mirror/commit/57a09e2f362ab8a8be84250fd4266b333a74b977
  - date: 2026-07-20T07:03:31.000+02:00 (commit committer date (forgeable; push date not exposed))
  - matched: nothing exact
  - relation: unclassified (suggested: UNCERTAIN_NEEDS_HUMAN)
  - snippet: libstdc++: Fix condition for stopping lazy zone expansion [PR116110]

At indicated by the pre-existing comment, the lazy zone expansion can be
only resumed from STD (save == 0) zone. However, the current condition
for stopping on DST (save 
- [github_commits] Openchip-Software/riscv-ime-gcc: libstdc++: Fix condition for stopping lazy zone expansion [PR116110]
  - https://github.com/Openchip-Software/riscv-ime-gcc/commit/63e144c9b6902d3e7694f206a49a8745ec0728cf
  - date: 2026-07-23T08:21:37.000+02:00 (commit committer date (forgeable; push date not exposed))
  - matched: nothing exact
  - relation: unclassified (suggested: UNCERTAIN_NEEDS_HUMAN)
  - snippet: libstdc++: Fix condition for stopping lazy zone expansion [PR116110]

At indicated by the pre-existing comment, the lazy zone expansion can be
only resumed from STD (save == 0) zone. However, the current condition
for stopping on DST (save 
- [github_commits] Ada-Rapporteur-Group/gcc-mirror: libstdc++: Fix condition for stopping lazy zone expansion [PR116110]
  - https://github.com/Ada-Rapporteur-Group/gcc-mirror/commit/57a09e2f362ab8a8be84250fd4266b333a74b977
  - date: 2026-07-20T07:03:31.000+02:00 (commit committer date (forgeable; push date not exposed))
  - matched: nothing exact
  - relation: unclassified (suggested: UNCERTAIN_NEEDS_HUMAN)
  - snippet: libstdc++: Fix condition for stopping lazy zone expansion [PR116110]

At indicated by the pre-existing comment, the lazy zone expansion can be
only resumed from STD (save == 0) zone. However, the current condition
for stopping on DST (save 
- [github_commits] iains/gcc-cxx-coroutines: libstdc++: Fix condition for stopping lazy zone expansion [PR116110]
  - https://github.com/iains/gcc-cxx-coroutines/commit/57a09e2f362ab8a8be84250fd4266b333a74b977
  - date: 2026-07-20T07:03:31.000+02:00 (commit committer date (forgeable; push date not exposed))
  - matched: nothing exact
  - relation: unclassified (suggested: UNCERTAIN_NEEDS_HUMAN)
  - snippet: libstdc++: Fix condition for stopping lazy zone expansion [PR116110]

At indicated by the pre-existing comment, the lazy zone expansion can be
only resumed from STD (save == 0) zone. However, the current condition
for stopping on DST (save 
- [github_commits] Ingramz/gcc-m32c: libstdc++: Fix condition for stopping lazy zone expansion [PR116110]
  - https://github.com/Ingramz/gcc-m32c/commit/57a09e2f362ab8a8be84250fd4266b333a74b977
  - date: 2026-07-20T07:03:31.000+02:00 (commit committer date (forgeable; push date not exposed))
  - matched: nothing exact
  - relation: unclassified (suggested: UNCERTAIN_NEEDS_HUMAN)
  - snippet: libstdc++: Fix condition for stopping lazy zone expansion [PR116110]

At indicated by the pre-existing comment, the lazy zone expansion can be
only resumed from STD (save == 0) zone. However, the current condition
for stopping on DST (save 
- [github_commits] kenrou60/gcc-rl78: libstdc++: Fix condition for stopping lazy zone expansion [PR116110]
  - https://github.com/kenrou60/gcc-rl78/commit/57a09e2f362ab8a8be84250fd4266b333a74b977
  - date: 2026-07-20T07:03:31.000+02:00 (commit committer date (forgeable; push date not exposed))
  - matched: nothing exact
  - relation: unclassified (suggested: UNCERTAIN_NEEDS_HUMAN)
  - snippet: libstdc++: Fix condition for stopping lazy zone expansion [PR116110]

At indicated by the pre-existing comment, the lazy zone expansion can be
only resumed from STD (save == 0) zone. However, the current condition
for stopping on DST (save 
- [github_commits] gcc-mirror/gcc: libstdc++: Fix condition for stopping lazy zone expansion [PR116110]
  - https://github.com/gcc-mirror/gcc/commit/57a09e2f362ab8a8be84250fd4266b333a74b977
  - date: 2026-07-20T07:03:31.000+02:00 (commit committer date (forgeable; push date not exposed))
  - matched: nothing exact
  - relation: unclassified (suggested: UNCERTAIN_NEEDS_HUMAN)
  - snippet: libstdc++: Fix condition for stopping lazy zone expansion [PR116110]

At indicated by the pre-existing comment, the lazy zone expansion can be
only resumed from STD (save == 0) zone. However, the current condition
for stopping on DST (save 
- [github_commits] D-Programming-GDC/gcc: libstdc++: Fix condition for stopping lazy zone expansion [PR116110]
  - https://github.com/D-Programming-GDC/gcc/commit/57a09e2f362ab8a8be84250fd4266b333a74b977
  - date: 2026-07-20T07:03:31.000+02:00 (commit committer date (forgeable; push date not exposed))
  - matched: nothing exact
  - relation: unclassified (suggested: UNCERTAIN_NEEDS_HUMAN)
  - snippet: libstdc++: Fix condition for stopping lazy zone expansion [PR116110]

At indicated by the pre-existing comment, the lazy zone expansion can be
only resumed from STD (save == 0) zone. However, the current condition
for stopping on DST (save 
- [github_commits] Masmiseim36/gcc: libstdc++: Fix condition for stopping lazy zone expansion [PR116110]
  - https://github.com/Masmiseim36/gcc/commit/57a09e2f362ab8a8be84250fd4266b333a74b977
  - date: 2026-07-20T07:03:31.000+02:00 (commit committer date (forgeable; push date not exposed))
  - matched: nothing exact
  - relation: unclassified (suggested: UNCERTAIN_NEEDS_HUMAN)
  - snippet: libstdc++: Fix condition for stopping lazy zone expansion [PR116110]

At indicated by the pre-existing comment, the lazy zone expansion can be
only resumed from STD (save == 0) zone. However, the current condition
for stopping on DST (save 
- [github_commits] notadragon/gnu_gcc: libstdc++: Fix condition for stopping lazy zone expansion [PR116110]
  - https://github.com/notadragon/gnu_gcc/commit/57a09e2f362ab8a8be84250fd4266b333a74b977
  - date: 2026-07-20T07:03:31.000+02:00 (commit committer date (forgeable; push date not exposed))
  - matched: nothing exact
  - relation: unclassified (suggested: UNCERTAIN_NEEDS_HUMAN)
  - snippet: libstdc++: Fix condition for stopping lazy zone expansion [PR116110]

At indicated by the pre-existing comment, the lazy zone expansion can be
only resumed from STD (save == 0) zone. However, the current condition
for stopping on DST (save 
- [github_commits] gnutools/gcc: libstdc++: Fix condition for stopping lazy zone expansion [PR116110]
  - https://github.com/gnutools/gcc/commit/57a09e2f362ab8a8be84250fd4266b333a74b977
  - date: 2026-07-20T07:03:31.000+02:00 (commit committer date (forgeable; push date not exposed))
  - matched: nothing exact
  - relation: unclassified (suggested: UNCERTAIN_NEEDS_HUMAN)
  - snippet: libstdc++: Fix condition for stopping lazy zone expansion [PR116110]

At indicated by the pre-existing comment, the lazy zone expansion can be
only resumed from STD (save == 0) zone. However, the current condition
for stopping on DST (save 
- [github_commits] AirCraft009/Icarus-cc: libstdc++: Fix condition for stopping lazy zone expansion [PR116110]
  - https://github.com/AirCraft009/Icarus-cc/commit/57a09e2f362ab8a8be84250fd4266b333a74b977
  - date: 2026-07-20T07:03:31.000+02:00 (commit committer date (forgeable; push date not exposed))
  - matched: nothing exact
  - relation: unclassified (suggested: UNCERTAIN_NEEDS_HUMAN)
  - snippet: libstdc++: Fix condition for stopping lazy zone expansion [PR116110]

At indicated by the pre-existing comment, the lazy zone expansion can be
only resumed from STD (save == 0) zone. However, the current condition
for stopping on DST (save 
- [github_commits] aboutrv-com/gcc: libstdc++: Fix condition for stopping lazy zone expansion [PR116110]
  - https://github.com/aboutrv-com/gcc/commit/57a09e2f362ab8a8be84250fd4266b333a74b977
  - date: 2026-07-20T07:03:31.000+02:00 (commit committer date (forgeable; push date not exposed))
  - matched: nothing exact
  - relation: unclassified (suggested: UNCERTAIN_NEEDS_HUMAN)
  - snippet: libstdc++: Fix condition for stopping lazy zone expansion [PR116110]

At indicated by the pre-existing comment, the lazy zone expansion can be
only resumed from STD (save == 0) zone. However, the current condition
for stopping on DST (save 
- [github_commits] Rust-GCC/gccrs: libstdc++: Fix condition for stopping lazy zone expansion [PR116110]
  - https://github.com/Rust-GCC/gccrs/commit/57a09e2f362ab8a8be84250fd4266b333a74b977
  - date: 2026-07-20T07:03:31.000+02:00 (commit committer date (forgeable; push date not exposed))
  - matched: nothing exact
  - relation: unclassified (suggested: UNCERTAIN_NEEDS_HUMAN)
  - snippet: libstdc++: Fix condition for stopping lazy zone expansion [PR116110]

At indicated by the pre-existing comment, the lazy zone expansion can be
only resumed from STD (save == 0) zone. However, the current condition
for stopping on DST (save 
- [github_commits] daniel-petrovic/gcc-contrib: libstdc++: Fix condition for stopping lazy zone expansion [PR116110]
  - https://github.com/daniel-petrovic/gcc-contrib/commit/57a09e2f362ab8a8be84250fd4266b333a74b977
  - date: 2026-07-20T07:03:31.000+02:00 (commit committer date (forgeable; push date not exposed))
  - matched: nothing exact
  - relation: unclassified (suggested: UNCERTAIN_NEEDS_HUMAN)
  - snippet: libstdc++: Fix condition for stopping lazy zone expansion [PR116110]

At indicated by the pre-existing comment, the lazy zone expansion can be
only resumed from STD (save == 0) zone. However, the current condition
for stopping on DST (save 
- [github_commits] aparticipantinit/clone-gcc16.2: libstdc++: Fix condition for stopping lazy zone expansion [PR116110]
  - https://github.com/aparticipantinit/clone-gcc16.2/commit/57a09e2f362ab8a8be84250fd4266b333a74b977
  - date: 2026-07-20T07:03:31.000+02:00 (commit committer date (forgeable; push date not exposed))
  - matched: nothing exact
  - relation: unclassified (suggested: UNCERTAIN_NEEDS_HUMAN)
  - snippet: libstdc++: Fix condition for stopping lazy zone expansion [PR116110]

At indicated by the pre-existing comment, the lazy zone expansion can be
only resumed from STD (save == 0) zone. However, the current condition
for stopping on DST (save 
- [github_commits] Prunt3D/gcc: libstdc++: Fix condition for stopping lazy zone expansion [PR116110]
  - https://github.com/Prunt3D/gcc/commit/63e144c9b6902d3e7694f206a49a8745ec0728cf
  - date: 2026-07-23T08:21:37.000+02:00 (commit committer date (forgeable; push date not exposed))
  - matched: nothing exact
  - relation: unclassified (suggested: UNCERTAIN_NEEDS_HUMAN)
  - snippet: libstdc++: Fix condition for stopping lazy zone expansion [PR116110]

At indicated by the pre-existing comment, the lazy zone expansion can be
only resumed from STD (save == 0) zone. However, the current condition
for stopping on DST (save 
- [github_commits] foss-for-mips-arc-processors/gcc: libstdc++: Fix condition for stopping lazy zone expansion [PR116110]
  - https://github.com/foss-for-mips-arc-processors/gcc/commit/63e144c9b6902d3e7694f206a49a8745ec0728cf
  - date: 2026-07-23T08:21:37.000+02:00 (commit committer date (forgeable; push date not exposed))
  - matched: nothing exact
  - relation: unclassified (suggested: UNCERTAIN_NEEDS_HUMAN)
  - snippet: libstdc++: Fix condition for stopping lazy zone expansion [PR116110]

At indicated by the pre-existing comment, the lazy zone expansion can be
only resumed from STD (save == 0) zone. However, the current condition
for stopping on DST (save 
- [github_commits] NFX749/homework: lab 4 Arhitectyra PK (Gavrilenko Semen PZ-23u-1)
  - https://github.com/NFX749/homework/commit/63ca047713ce7ad0ad2a8c6f5b4b7daeeeb8cb6c
  - date: 2024-05-03T13:45:30.000+03:00 (commit committer date (forgeable; push date not exposed))
  - matched: value:23u-1
  - relation: unclassified (suggested: RELATED_BUT_DIFFERENT)
  - snippet: lab 4 Arhitectyra PK (Gavrilenko Semen PZ-23u-1)
- [github_commits] OpenTokenRegistry/otr.cash: add EMRDAO-23U (#1)
  - https://github.com/OpenTokenRegistry/otr.cash/commit/2e96b383d88af897b9347c2e2073847389c0d776
  - date: 2023-05-26T15:56:21.000-04:00 (commit committer date (forgeable; push date not exposed))
  - matched: nothing exact
  - relation: unclassified (suggested: UNCERTAIN_NEEDS_HUMAN)
  - snippet: add EMRDAO-23U (#1)
- [github_commits] TribeWarez/Angels-95: fix: resolve STAGE-2-FIX markers, small-bush scales, bb_wall_13 path; wire worldcheck into CI
  - https://github.com/TribeWarez/Angels-95/commit/50287227bf76d392478eb5df03d808c124228a80
  - date: 2026-10-01T05:13:56.000+02:00 (commit committer date (forgeable; push date not exposed))
  - matched: nothing exact
  - relation: unclassified (suggested: UNCERTAIN_NEEDS_HUMAN)
  - snippet: fix: resolve STAGE-2-FIX markers, small-bush scales, bb_wall_13 path; wire worldcheck into CI

World-file fixes (verified by tools/worldcheck after each step):

  * World_endless_snow - all 8 # STAGE-2-FIX: marker blocks removed.
    Exact 
- [github_commits] NFX749/homework: Merge branch 'master' into 'main'
  - https://github.com/NFX749/homework/commit/f0e796cfe52e9944c848f223b2436cbd5ca96cd4
  - date: 2023-09-25T16:52:20.000Z (commit committer date (forgeable; push date not exposed))
  - matched: value:23u-1
  - relation: unclassified (suggested: RELATED_BUT_DIFFERENT)
  - snippet: Merge branch 'master' into 'main'

Add README.md

See merge request dnu.fpm/cross-platform-programming-2023-2024/pzu/pz-23u-1/Gavrilenko/homework!1
- [github_commits] digiscalability/portfolio-island: Grow the world to R=75 and separate the two unit systems
  - https://github.com/digiscalability/portfolio-island/commit/45749b7a4568fc28e08a45d5f0bd7761d8485bdb
  - date: 2026-08-10T13:28:08.000+10:00 (commit committer date (forgeable; push date not exposed))
  - matched: nothing exact
  - relation: unclassified (suggested: UNCERTAIN_NEEDS_HUMAN)
  - snippet: Grow the world to R=75 and separate the two unit systems

The radius was declared at a call site (`new Island(50)` in GameScene), so
nothing else could read it and everything that needed it kept a copy. This
moves it to WorldScale.ts and co
- [github_commits] Dark417/1voyager: Add 2080, 416, 2270 with practice-log entries
  - https://github.com/Dark417/1voyager/commit/f7bae072b448835e21aa936d16a5d7a09347cae2
  - date: 2026-09-20T16:25:18.000-05:00 (commit committer date (forgeable; push date not exposed))
  - matched: nothing exact
  - relation: unclassified (suggested: UNCERTAIN_NEEDS_HUMAN)
  - snippet: Add 2080, 416, 2270 with practice-log entries

- 26U/1.ds-design.md + 1.ds-design-java.md: 2080 Range Frequency Query
- 26U/1.dp.md: 416 Partition Equal Subset Sum, 1D rolling row + 2D table
- 26U/2.prefixsum.md: 2270 Number of Ways to Spli
- [github_commits] Dark417/1voyager: Add Java refresher: NeetCode 150, OOP design, and DS design in Java
  - https://github.com/Dark417/1voyager/commit/e963f8c4b8cb2d7f070ce2f0c1003878b56c1690
  - date: 2026-08-18T23:40:29.000Z (commit committer date (forgeable; push date not exposed))
  - matched: nothing exact
  - relation: unclassified (suggested: UNCERTAIN_NEEDS_HUMAN)
  - snippet: Add Java refresher: NeetCode 150, OOP design, and DS design in Java

Three new topic files under 26U/ for refreshing Java before interviews.

26U/0.nc150-java.md
- Section 1: Java coding-interview syntax toolkit (primitives and overflow,
  
- [github_commits] iekcorbar/iekcorbar: Krampus visueel groter (eigenaar: 'eerst krampus visueel groter... verschil tussen grootte in model en visueel in game?'
  - https://github.com/iekcorbar/iekcorbar/commit/9848a3b774eb3ad7dc3dcb4d54911c6d1c019ab9
  - date: 2026-11-19T10:55:08.000+01:00 (commit committer date (forgeable; push date not exposed))
  - matched: nothing exact
  - relation: unclassified (suggested: UNCERTAIN_NEEDS_HUMAN)
  - snippet: Krampus visueel groter (eigenaar: 'eerst krampus visueel groter... verschil tussen grootte in model en visueel in game?'): inzicht gemeten - de display-transform in de model-json geldt alleen voor icons/hand, ItemDisplay-entities renderen p
- [github_commits] Dark417/1voyager: Add Java synchronization section to the data structure design file
  - https://github.com/Dark417/1voyager/commit/eb8f19bfff2a676990fd3b2a6318355ebe4c6974
  - date: 2026-08-18T23:57:42.000Z (commit committer date (forgeable; push date not exposed))
  - matched: nothing exact
  - relation: unclassified (suggested: UNCERTAIN_NEEDS_HUMAN)
  - snippet: Add Java synchronization section to the data structure design file

New `## Synchronization` section in 26U/1.ds-design-java.md, covering the
IDE-based OA and machine-coding round where a structure has to be made safe
under concurrency.

To
- [github_commits] agent-maestro/machlib: docs: older pages quote the grounded theorems' pre-09-14 form (R1)
  - https://github.com/agent-maestro/machlib/commit/6dfeebdcd521f9706fdba5ddbf1026faa637a494
  - date: 2026-10-14T15:01:29.000-07:00 (commit committer date (forgeable; push date not exposed))
  - matched: nothing exact
  - relation: unclassified (suggested: UNCERTAIN_NEEDS_HUMAN)
  - snippet: docs: older pages quote the grounded theorems' pre-09-14 form (R1)

The owner's ruling R1 (2026-10-14) accepts the restatement of the 27
Certcom "grounded" headline theorems and asks that public text quoting
them in their stronger, pre-2026
- [github_commits] Lyoma-Is/JsReact: react_27u_1
  - https://github.com/Lyoma-Is/JsReact/commit/813afddb177bfba95916a28a70a461095d80184e
  - date: 2023-08-31T09:46:08.000+03:00 (commit committer date (forgeable; push date not exposed))
  - matched: nothing exact
  - relation: unclassified (suggested: UNCERTAIN_NEEDS_HUMAN)
  - snippet: react_27u_1
- [github_commits] SymoHTL/Kurz: End the C# compiler on a continue by a label, and answer the rounds of 925, 926 and 927 (#932)
  - https://github.com/SymoHTL/Kurz/commit/da926fca97daf7ad214ab4c75641fbb56e91a236
  - date: 2026-12-24T15:49:27.000+01:00 (commit committer date (forgeable; push date not exposed))
  - matched: nothing exact
  - relation: unclassified (suggested: LATER_THAN_CLAIM)
  - snippet: End the C# compiler on a continue by a label, and answer the rounds of 925, 926 and 927 (#932)

## What and why

Two defects of the C# compiler, and the findings of the rounds of pull requests 925, 926 and 927 (issues 39 and 19) in the comp
- [zenodo] Romeinse Schaal (High Res)
  - https://zenodo.org/records/10216915
  - date: 2018-09-04 (Zenodo publication date)
  - matched: nothing exact
  - relation: unclassified (suggested: UNCERTAIN_NEEDS_HUMAN)
  - snippet: * **Inventarisnummer:**	36382
* **Beschrijving:**	Vogelschaal; Eggers Typ 107 (Bronzebecken gerippt mit standring); schelpvormige schaal met een diameter van 42 cm en een hoogte van 10 cm, waarvan de wand opgebouwd is uit 33 ribbels. De wan
- [zenodo] Romeinse Schaal (Low Res)
  - https://zenodo.org/records/10324981
  - date: 2018-09-04 (Zenodo publication date)
  - matched: nothing exact
  - relation: unclassified (suggested: UNCERTAIN_NEEDS_HUMAN)
  - snippet: * **Inventarisnummer:**	36382
* **Beschrijving:**	Vogelschaal; Eggers Typ 107 (Bronzebecken gerippt mit standring); schelpvormige schaal met een diameter van 42 cm en een hoogte van 10 cm, waarvan de wand opgebouwd is uit 33 ribbels. De wan
- [zenodo] Rieppelophis Scanferla & Smith & Schaal 2016
  - https://zenodo.org/records/5450925
  - date: 2016-01-31 (Zenodo publication date)
  - matched: nothing exact
  - relation: unclassified (suggested: UNCERTAIN_NEEDS_HUMAN)
  - snippet:  RIEPPELOPHIS ERMANNORUM  (SCHAAL &amp; BASZIO, 2004) COMB. NOV.      Holotype      SMF ME 1812, five trunk vertebrae.      Locality and horizon      Middle Messel Formation, Messel Pit near Darmstadt (Germany), middle Eocene (MP 11).      
- [zenodo] Zur Aetiologie der Hautwarzen
  - https://zenodo.org/records/2461495
  - date: 1896-12-01 (Zenodo publication date)
  - matched: nothing exact
  - relation: unclassified (suggested: UNCERTAIN_NEEDS_HUMAN)
  - snippet: n/a
- [zenodo] Beobachtungen des Cometen 1900 b
  - https://zenodo.org/records/2186766
  - date: 1900-01-01 (Zenodo publication date)
  - matched: nothing exact
  - relation: unclassified (suggested: UNCERTAIN_NEEDS_HUMAN)
  - snippet: n/a
- [zenodo] Nakoming en niet-nakoming; een glijdende schaal
  - https://zenodo.org/records/3392282
  - date: 1991-12-01 (Zenodo publication date)
  - matched: nothing exact
  - relation: unclassified (suggested: UNCERTAIN_NEEDS_HUMAN)
  - snippet: Nakoming en niet-nakoming; een glijdende schaal
- [zenodo] Open schaal uit de late ijzertijd
  - https://zenodo.org/records/10382035
  - date: 2016-09-08 (Zenodo publication date)
  - matched: nothing exact
  - relation: unclassified (suggested: UNCERTAIN_NEEDS_HUMAN)
  - snippet: Deze vrijwel complete pot werd gevonden tijdens de opgraving aan de Mierennest te Belsele (Sint-Niklaas) in 2015.
Typologie: type 13 volgens van den Broeke. Open schaal of kom, met 'S' tot 'Z'-profiel.
Datering: komt hoofdzakelijk voor tuss
- [zenodo] Het kindergraf van Assenrade: Schaal
  - https://zenodo.org/records/10337677
  - date: 2021-05-28 (Zenodo publication date)
  - matched: nothing exact
  - relation: unclassified (suggested: UNCERTAIN_NEEDS_HUMAN)
  - snippet: 4000 jaar geleden overleed er een jongen. Zijn graf is in 2014 teruggevonden door archeologen. Hij is begraven in Hattem en zijn ouders gaven hem een kostbare aardewerken klokbeker en een schaal mee in zijn graf. 

Deze schaal is een bijzon
- [zenodo] A Simple Method for the Determination of Vanadium in Ores and Metallurgical Products.
  - https://zenodo.org/records/2207529
  - date: 1921-08-01 (Zenodo publication date)
  - matched: nothing exact
  - relation: unclassified (suggested: UNCERTAIN_NEEDS_HUMAN)
  - snippet: n/a
- [zenodo] Über hochschmelzende Säuren des Japanwachses, insbesondere über Nonadecamethylen-dicarbonsäure
  - https://zenodo.org/records/2162235
  - date: 1907-10-01 (Zenodo publication date)
  - matched: nothing exact
  - relation: unclassified (suggested: UNCERTAIN_NEEDS_HUMAN)
  - snippet: n/a
- [crossref] On Generalized Schur Numbers
  - https://doi.org/10.1080/10586458.2015.1070776
  - date: 2015-12-16 (published)
  - matched: term:generalized Schur numbers
  - relation: unclassified (suggested: RELATED_BUT_DIFFERENT)
- [crossref] Off-Diagonal Generalized Schur Numbers
  - https://doi.org/10.1006/aama.2000.0718
  - date: 2001-04 (published)
  - matched: term:generalized Schur numbers
  - relation: unclassified (suggested: RELATED_BUT_DIFFERENT)
- [crossref] On a Variation of Schur Numbers
  - https://doi.org/10.1007/s003730070020
  - date: 2000-06-01 (published)
  - matched: nothing exact
  - relation: unclassified (suggested: UNCERTAIN_NEEDS_HUMAN)
- [crossref] STRICT SCHUR NUMBERS
  - https://doi.org/10.1515/9783110298161.346
  - date: 2014-05-09 (published)
  - matched: nothing exact
  - relation: unclassified (suggested: UNCERTAIN_NEEDS_HUMAN)
- [crossref] Segmentation of retinal layers from OCT scans
  - https://doi.org/10.1016/b978-0-12-817438-8.00006-7
  - date: 2020 (published)
  - matched: nothing exact
  - relation: unclassified (suggested: UNCERTAIN_NEEDS_HUMAN)
- [crossref] Retinal Layers OCT Scans 3-D Segmentation
  - https://doi.org/10.1109/ist48021.2019.9010224
  - date: 2019-12 (published)
  - matched: nothing exact
  - relation: unclassified (suggested: UNCERTAIN_NEEDS_HUMAN)
- [crossref] A note on the Schur and Phillips lemmas
  - https://doi.org/10.1016/j.topol.2022.108229
  - date: 2022-10 (published)
  - matched: nothing exact
  - relation: unclassified (suggested: UNCERTAIN_NEEDS_HUMAN)
- [crossref] 75 Jahre Schuh Schaal
  - https://doi.org/10.53458/bjb.v11i.9156
  - date: 2023-12-22 (published)
  - matched: nothing exact
  - relation: unclassified (suggested: UNCERTAIN_NEEDS_HUMAN)
- [crossref] Exact Schur-Stability Regions and Computational Controller Selection for Delayed Scalar Discrete-Time Systems
  - https://doi.org/10.3390/a19100823
  - date: 2026-09-24 (published)
  - matched: nothing exact
  - relation: unclassified (suggested: UNCERTAIN_NEEDS_HUMAN)
- [crossref] Schaal, Solange
  - https://doi.org/10.1093/benz/9780199773787.article.b00161938
  - date: 2011-10-31 (published)
  - matched: nothing exact
  - relation: unclassified (suggested: UNCERTAIN_NEEDS_HUMAN)
- [primary_repo_readmes] jerryj6/book-ramsey-schur README
  - https://github.com/jerryj6/book-ramsey-schur
  - date: unknown (current README (undated; check commit history))
  - matched: term:generalized Schur numbers
  - relation: RELATED_BUT_DIFFERENT — Human-confirmed neighbouring work: Ahmed-Schaal families (4,4),(4,5),(4,6),(5,5); does not claim (4,8), (5,6), (4,9) or (5,7).
  - snippet: For generalized Schur numbers `S(3;s,t,u)` — the least N such that every
- [primary_repo_readmes] mjbommar/axeyum README
  - https://github.com/mjbommar/axeyum
  - date: unknown (current README (undated; check commit history))
  - matched: nothing exact
  - relation: RELATED_BUT_DIFFERENT — Human-confirmed neighbouring finite Schur values (2026-08-14 commit); no infinite families (4,8)/(5,6)/(4,9)/(5,7).
- [primary_repo_readmes] mathdiscoveries/stable-schur README
  - https://github.com/mathdiscoveries/stable-schur
  - date: unknown (current README (undated; check commit history))
  - matched: term:generalized Schur numbers
  - relation: RELATED_BUT_DIFFERENT — Human-confirmed neighbouring family S(3;4,7,u)=20u-1, provisional; does not claim the four families here.
  - snippet: - **Aaron Robertson and Daniel Schaal**, *Off-diagonal generalized Schur numbers*, Advances in Applied Mathematics 26 (2001), no. 3, 252–257, `doi:10.1006/aama.2000.0718` (2-colour threshold $S(2; s, t) = st - t - 1$; paywalled full text un

## What was NOT checked

- private repositories and off-index work (chats, posts, blogs)
- whether neighbouring or general results imply this value (human judgement)
- proof correctness beyond any checker rerun reported above
- GitHub code search (requires authentication) unless listed as run
- commit diffs (commit search covers messages only)
- github_code: not_run requires authentication; not run in this mode

Prepared with AI assistance. This tool does not prove mathematics and never declares priority.
