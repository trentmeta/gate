# Gate receipt: Headline: Claude proves a 7-year-old cryptography conjecture

- Claim: External headline claims a proved result; the source repository describes its own contents as rough, unrefereed working notes
- Claim date: 2026-12-22
- Searched at (UTC): 2026-12-24T21:16:37.086923+00:00
- Receipts are a snapshot. Re-run the gate the same day before any public claim.

## Verdict (three independent axes)

- Prior art: **UNRESOLVED_INCOMPLETE_SEARCH** — required source(s) incomplete/failed: github_commits, gitlab_projects; a clean verdict is unreachable this run
- Checker: **CHECKER_NOT_RUN** — no checker command provided
- Headline: **HEADLINE_OVERSTATED_VS_SOURCE** — human-confirmed: headline is stronger than the source's own caveats

Headline checked: "Anthropic's Claude proves a 7-year-old cryptography conjecture while reviewing a proposal to make Bitcoin quantum-resistant"
Source's own caveat lines:
> This repo contains rough notes and working ideas related to cryptography research. Unless otherwise specified, these notes are presented “as is”, without warranty of any kind. By sharing these unpolis

## Safe wording

- Say: prior-art status is unresolved; do not announce until the incomplete search/classification is finished.
- Say: the headline is stronger than the source's own wording; quote the source's caveats, not the headline.
- Scope caveat that must travel with the claim: statement-level audit only; proof correctness was not checked by this demo
- Scope caveat that must travel with the claim: quote the source's caveats, not the headline
- Not checked: private repositories and off-index work (chats, posts, blogs); whether neighbouring or general results imply this value (human judgement); proof correctness beyond any checker rerun reported above; GitHub code search (requires authentication) unless listed as run; commit diffs (commit search covers messages only); github_code: not_run requires authentication; not run in this mode; gitlab_projects: error Rate limit exceeded; see https://docs.gitlab.com/user/gitlab_com/rate_limits/ for more details  (rate limited; hard stop for this provider this run)

## Sources searched

| Source | Status | Queries | Total | Inspected | Notes |
|---|---|---|---|---|---|
| github_repositories | ok | 1 | 8 | 8 | repository names/descriptions only; README contents not indexed here |
| github_commits | ok | 1 | 4556841 | 125 | commit messages only; commit diffs are NOT searched by this API; INCOMPLETE |
| github_code | not_run | 0 | — | 0 | requires authentication; not run in this mode |
| gitlab_projects | error | 1 | — | 0 | Rate limit exceeded; see https://docs.gitlab.com/user/gitlab_com/rate_limits/ for more details  (rate limited; hard stop for this provider this run) |
| oeis | ok | 1 | — | 0 | OEIS can be stale; absence here is not evidence a value is open |
| arxiv | ok | 1 | — | 0 | title/abstract/metadata search, not full text |
| zenodo | ok | 1 | — | 10 |  |
| crossref | ok | 1 | — | 10 | published-paper metadata; relevance ranking is loose, hits are candidates |
| primary_repo_readmes | ok | 1 | — | 1 |  |

- github_repositories queries: `crypto-notes anthropic`
- github_commits queries: `crypto-notes`
- gitlab_projects queries: `crypto-notes`
- oeis queries: `crypto-notes`
- arxiv queries: `SPHINCS conjecture`
- zenodo queries: `crypto-notes`
- crossref queries: `SPHINCS`
- primary_repo_readmes queries: `anthropics/crypto-notes`

## Candidate hits (a hit is a candidate, not a prior claim)

- [github_repositories] alexcarterhq/crypto-notes-ranked
  - https://github.com/alexcarterhq/crypto-notes-ranked
  - date: 2026-12-22T20:46:32Z (repository created)
  - matched: identifier:crypto-notes
  - relation: unclassified (suggested: UNCERTAIN_NEEDS_HUMAN)
  - snippet: An independent, searchable guide to Anthropic’s crypto-notes, ranked by potential impact.
- [github_repositories] pangkeng123/crypto-notes-four-gate-audit
  - https://github.com/pangkeng123/crypto-notes-four-gate-audit
  - date: 2026-12-24T05:52:27Z (repository created)
  - matched: identifier:crypto-notes
  - relation: unclassified (suggested: LATER_THAN_CLAIM)
  - snippet: Four-gate audit of 22 selected notes from anthropics/crypto-notes (S10 + A12)
- [github_repositories] Deicyde/crypto-notes-audit
  - https://github.com/Deicyde/crypto-notes-audit
  - date: 2026-12-22T20:52:45Z (repository created)
  - matched: identifier:crypto-notes
  - relation: unclassified (suggested: UNCERTAIN_NEEDS_HUMAN)
  - snippet: Independent specification review of anthropics/crypto-notes, with Lean regression proofs, source mappings, and reproducible checks.
- [github_repositories] rpinho/claude-crypto-notes
  - https://github.com/rpinho/claude-crypto-notes
  - date: 2026-12-22T22:03:08Z (repository created)
  - matched: identifier:crypto-notes
  - relation: unclassified (suggested: UNCERTAIN_NEEDS_HUMAN)
  - snippet: Independent Lean 4 kernel replay & claim audit of anthropics/crypto-notes (223-note census + executable witnesses)
- [github_repositories] jasonphillip/crypto-notes-reproduction
  - https://github.com/jasonphillip/crypto-notes-reproduction
  - date: 2026-12-23T01:21:49Z (repository created)
  - matched: identifier:crypto-notes
  - relation: unclassified (suggested: LATER_THAN_CLAIM)
  - snippet: Re-runs the Lean proof checker for the 204 theory notes in Anthropic's crypto-notes on a DGX Spark and records the results.
- [github_repositories] OmniCAS/crypto-notes-guide
  - https://github.com/OmniCAS/crypto-notes-guide
  - date: 2026-12-23T07:03:44Z (repository created)
  - matched: identifier:crypto-notes
  - relation: unclassified (suggested: LATER_THAN_CLAIM)
  - snippet: Chinese guide to anthropics/crypto-notes: every note grouped by its own index, with Chinese titles, in-depth guides, and the original text and files side by side
- [github_repositories] steph4n-gh/antmath
  - https://github.com/steph4n-gh/antmath
  - date: 2026-12-24T02:51:39Z (repository created)
  - matched: identifier:crypto-notes
  - relation: unclassified (suggested: LATER_THAN_CLAIM)
  - snippet: Independent cryptanalysis, 315 Lean 4 QROM proofs, NIST R3 threshold proofs, and hardened PQ libraries for anthropics/crypto-notes
- [github_repositories] tonerio/cryptonotes_kernel_audit
  - https://github.com/tonerio/cryptonotes_kernel_audit
  - date: 2026-12-23T04:02:30Z (repository created)
  - matched: identifier:crypto-notes
  - relation: unclassified (suggested: LATER_THAN_CLAIM)
  - snippet: Independent Linux Lean 4.34.1 kernel replay and semantic boundary audit of eight formal developments in anthropics/crypto-notes
- [github_commits] snowd-zk/zksnowd-research: Add Anthropic crypto-notes 222 Korean working-note index (/crypto-notes/)
  - https://github.com/snowd-zk/zksnowd-research/commit/434ec1b3a7f1f4fa24d2f32404f974b77c738456
  - date: 2026-12-23T08:26:55.000+09:00 (commit committer date (forgeable; push date not exposed))
  - matched: identifier:crypto-notes
  - relation: unclassified (suggested: LATER_THAN_CLAIM)
  - snippet: Add Anthropic crypto-notes 222 Korean working-note index (/crypto-notes/)
- [github_commits] actions-marketplace-validations/Solizardking_Crust: Merge pull request #166 from Solizardking/feat/crypto-notes-svm
  - https://github.com/actions-marketplace-validations/Solizardking_Crust/commit/e28ec613fe0bb594262893dc12d18557744f9f99
  - date: 2026-12-22T16:54:57.000-05:00 (commit committer date (forgeable; push date not exposed))
  - matched: identifier:crypto-notes
  - relation: unclassified (suggested: UNCERTAIN_NEEDS_HUMAN)
  - snippet: Merge pull request #166 from Solizardking/feat/crypto-notes-svm

crust note: crypto-notes-style SVM research notes (crust-svm-research/v1)
- [github_commits] ivanmmurciaua/ai-math-radar: Merge pull request #128 from ivanmmurciaua/feat/crypto-notes-review
  - https://github.com/ivanmmurciaua/ai-math-radar/commit/3c0a0b95edf33b422bba5d32ee0afde8f115d25e
  - date: 2026-12-23T10:25:27.000+01:00 (commit committer date (forgeable; push date not exposed))
  - matched: identifier:crypto-notes
  - relation: unclassified (suggested: LATER_THAN_CLAIM)
  - snippet: Merge pull request #128 from ivanmmurciaua/feat/crypto-notes-review

anthropics/crypto-notes: what touches our pages
- [github_commits] actions-marketplace-validations/Solizardking_Crust: Merge pull request #177 from Solizardking/research/crypto-notes-catalog
  - https://github.com/actions-marketplace-validations/Solizardking_Crust/commit/1643befd9ec69c3c57dbfe1932e33398d3166630
  - date: 2026-12-22T17:04:34.000-05:00 (commit committer date (forgeable; push date not exposed))
  - matched: identifier:crypto-notes
  - relation: unclassified (suggested: UNCERTAIN_NEEDS_HUMAN)
  - snippet: Merge pull request #177 from Solizardking/research/crypto-notes-catalog

Catalog pinned Solana crypto-notes research branches
- [github_commits] cherninkiy/cryptogeddec: docs: add December 2026 post on Anthropic crypto-notes release
  - https://github.com/cherninkiy/cryptogeddec/commit/50e09503885371ccb60511c5ae53b4638e9479af
  - date: 2026-12-23T09:35:24.000+03:00 (commit committer date (forgeable; push date not exposed))
  - matched: identifier:crypto-notes
  - relation: unclassified (suggested: LATER_THAN_CLAIM)
  - snippet: docs: add December 2026 post on Anthropic crypto-notes release

Cover the single-commit crypto-notes repository, the cryptanalysis policy update, selected notes and the verification gap between AI-generated results and independent review.
- [github_commits] Fly-Tan/BackDoor-CTF-2026: Merge branch 'main' of https://github.com/Fly-Tan/BackDoor-CTF-2026
  - https://github.com/Fly-Tan/BackDoor-CTF-2026/commit/1b7ffc85b1b0994ffc537eea63096fb982d35b98
  - date: 2026-12-21T13:56:38.000+08:00 (commit committer date (forgeable; push date not exposed))
  - matched: nothing exact
  - relation: unclassified (suggested: UNCERTAIN_NEEDS_HUMAN)
  - snippet: Merge branch 'main' of https://github.com/Fly-Tan/BackDoor-CTF-2026

# Conflicts:
#	.gitignore
#	Crypto/Silicon Wrapped/recreate/README.md
#	Crypto/Silicon Wrapped/recreate/RECREATE-NOTE.md
#	Crypto/Silicon Wrapped/recreate/solve/solve.py
#
- [github_commits] trustless-ai/lean-replay-watch: crypto-notes: weekly lane for note 000011 and the VCVio revision note 000222 uses
  - https://github.com/trustless-ai/lean-replay-watch/commit/19e5e2ddcfcaabafe31c830453fceafc1754d9fb
  - date: 2026-12-23T13:02:47.000Z (commit committer date (forgeable; push date not exposed))
  - matched: identifier:crypto-notes
  - relation: unclassified (suggested: LATER_THAN_CLAIM)
  - snippet: crypto-notes: weekly lane for note 000011 and the VCVio revision note 000222 uses

Every Wednesday at 04:41 UTC on x86_64 and arm64, at anthropics/crypto-notes a9d52cd5,
each verdict kept apart and never added together:
- 000011: its own ch
- [github_commits] piloking/linejs-app: feat(crypto,note): linejs async/WebCrypto crypto, abolish note title (v0.8.6)
  - https://github.com/piloking/linejs-app/commit/d2ea79ec3049d79bdf5a2ec87c355cfc2a2a8dba
  - date: 2026-12-20T17:10:08.000Z (commit committer date (forgeable; push date not exposed))
  - matched: nothing exact
  - relation: unclassified (suggested: UNCERTAIN_NEEDS_HUMAN)
  - snippet: feat(crypto,note): linejs async/WebCrypto crypto, abolish note title (v0.8.6)
- [github_commits] agilira/ringil-agent-sdk: [chore](deps): Bump github.com/ProtonMail/go-crypto in /cmd/ringil
  - https://github.com/agilira/ringil-agent-sdk/commit/396f4ea6af210e2c3f36e81227e293b08b0e93cf
  - date: 2026-12-10T11:09:27.000Z (commit committer date (forgeable; push date not exposed))
  - matched: nothing exact
  - relation: unclassified (suggested: UNCERTAIN_NEEDS_HUMAN)
  - snippet: [chore](deps): Bump github.com/ProtonMail/go-crypto in /cmd/ringil

Bumps [github.com/ProtonMail/go-crypto](https://github.com/ProtonMail/go-crypto) in `/cmd/ringil` from 1.3.0 to 1.5.2.


Updates `github.com/ProtonMail/go-crypto` from 1.3.
- [github_commits] RustedOne/SEC-250-01-Computer-Network-Security---Fall-2026-2026FA-: Add Week 6: Crypto page and move crypto notes from Week 5
  - https://github.com/RustedOne/SEC-250-01-Computer-Network-Security---Fall-2026-2026FA-/commit/cccea36a5a7db85cfd1fdee21332a88f0ea173d8
  - date: 2026-12-07T09:34:11.000-05:00 (commit committer date (forgeable; push date not exposed))
  - matched: nothing exact
  - relation: unclassified (suggested: UNCERTAIN_NEEDS_HUMAN)
  - snippet: Add Week 6: Crypto page and move crypto notes from Week 5

Merges the Mod 6 cryptography slides with the existing Week 6 notes
and the crypto notes that were on the Week 5 page.

Co-Authored-By: Claude Opus 5.5 <noreply@anthropic.com>
Claud
- [github_commits] Cofson/pq-council: M56: one page per bank, Anthropic crypto-notes and other news (#85)
  - https://github.com/Cofson/pq-council/commit/b7256babffc4fe9668c109e7e5895517e3147118
  - date: 2026-12-23T05:02:13.000+01:00 (commit committer date (forgeable; push date not exposed))
  - matched: identifier:crypto-notes
  - relation: unclassified (suggested: LATER_THAN_CLAIM)
  - snippet: M56: one page per bank, Anthropic crypto-notes and other news (#85)

* M56: one page per bank (and per insurer once published); new researcher news

* M56: add Anthropic crypto-notes (22 Dec) to news and the explainer
- [github_commits] molefes415-crypto/testnestea: Move MT5 API rule into its folder notes
  - https://github.com/molefes415-crypto/testnestea/commit/8ca282f7435425bce46af03ac75f894bda317375
  - date: 2026-12-14T23:59:02.000Z (commit committer date (forgeable; push date not exposed))
  - matched: nothing exact
  - relation: unclassified (suggested: UNCERTAIN_NEEDS_HUMAN)
  - snippet: Move MT5 API rule into its folder notes

Co-authored-by: molefes415-crypto <249830679+molefes415-crypto@users.noreply.github.com>
- [github_commits] firedash/ai-bombshell-tracker: Update 2026-12-24: add anthropic-claude-222-crypto-notes (review); re-check notes on labs-classical-crypto-weaknesses an
  - https://github.com/firedash/ai-bombshell-tracker/commit/ad733bd3d8d6b9cee59f266f257aaf7d2b99a3fe
  - date: 2026-12-24T18:35:11.000Z (commit committer date (forgeable; push date not exposed))
  - matched: identifier:crypto-notes
  - relation: unclassified (suggested: LATER_THAN_CLAIM)
  - snippet: Update 2026-12-24: add anthropic-claude-222-crypto-notes (review); re-check notes on labs-classical-crypto-weaknesses and openai-bsd-rank-conjecture, with a new source; no status changes

Co-Authored-By: Claude Fable 5.2 <noreply@anthropic.
- [github_commits] gipyeong-lee/gipyeong-lee.github.io: post: Anthropic's Crypto-Notes
  - https://github.com/gipyeong-lee/gipyeong-lee.github.io/commit/16982efdb4b385e822af264d7652f4f4b4e52e66
  - date: 2026-12-23T22:29:07.000+09:00 (commit committer date (forgeable; push date not exposed))
  - matched: identifier:crypto-notes
  - relation: unclassified (suggested: LATER_THAN_CLAIM)
  - snippet: post: Anthropic's Crypto-Notes

Auto-published by AI blog daemon.
Slug: 2026-12-23-Anthropics-Crypto-Notes
Source: hackernews
Languages: en,ja,ko,zh-cn,zh-tw
Fact-check revisions: 0
Run ID: 6246
- [github_commits] actions-marketplace-validations/Solizardking_Crust: Add crust note: crypto-notes-style SVM research notes (crust-svm-research/v1)
  - https://github.com/actions-marketplace-validations/Solizardking_Crust/commit/ce969714596569f28b15ec843503615b96e008ee
  - date: 2026-12-22T21:45:33.000Z (commit committer date (forgeable; push date not exposed))
  - matched: identifier:crypto-notes
  - relation: unclassified (suggested: UNCERTAIN_NEEDS_HUMAN)
  - snippet: Add crust note: crypto-notes-style SVM research notes (crust-svm-research/v1)

crust note init/check/validate package a Solana/SVM research note in the
format of Anthropic's crypto-notes (README claim/proved/trusted/check
sections, a genera
- [github_commits] reuteras/MacBook-lock: deps: bump github.com/apple/swift-crypto from 5.3.0 to 5.4.0
  - https://github.com/reuteras/MacBook-lock/commit/a2ccc91e65c618d4d0d9f32cdcab6c1581ce0c8a
  - date: 2026-12-24T16:25:15.000Z (commit committer date (forgeable; push date not exposed))
  - matched: nothing exact
  - relation: unclassified (suggested: LATER_THAN_CLAIM)
  - snippet: deps: bump github.com/apple/swift-crypto from 5.3.0 to 5.4.0

Bumps [github.com/apple/swift-crypto](https://github.com/apple/swift-crypto) from 5.3.0 to 5.4.0.
- [Release notes](https://github.com/apple/swift-crypto/releases)
- [Commits](ht
- [github_commits] thanna96/CryptoChat-Next: Bump @matrix-org/matrix-sdk-crypto-wasm from 18.9.2 to 19.3.1
  - https://github.com/thanna96/CryptoChat-Next/commit/e0977806e882dedf828908125d4a662d1ded4e5f
  - date: 2026-12-23T00:34:55.000Z (commit committer date (forgeable; push date not exposed))
  - matched: nothing exact
  - relation: unclassified (suggested: LATER_THAN_CLAIM)
  - snippet: Bump @matrix-org/matrix-sdk-crypto-wasm from 18.9.2 to 19.3.1

Bumps [@matrix-org/matrix-sdk-crypto-wasm](https://github.com/matrix-org/matrix-sdk-crypto-wasm) from 18.9.2 to 19.3.1.
- [Release notes](https://github.com/matrix-org/matrix-sd
- [github_commits] thanna96/CryptoChat-Next: Bump @matrix-org/matrix-sdk-crypto-wasm from 18.9.2 to 19.3.1
  - https://github.com/thanna96/CryptoChat-Next/commit/68c212a720a3a71b437a166a4869c3fd252a5924
  - date: 2026-12-22T17:25:31.000Z (commit committer date (forgeable; push date not exposed))
  - matched: nothing exact
  - relation: unclassified (suggested: UNCERTAIN_NEEDS_HUMAN)
  - snippet: Bump @matrix-org/matrix-sdk-crypto-wasm from 18.9.2 to 19.3.1

Bumps [@matrix-org/matrix-sdk-crypto-wasm](https://github.com/matrix-org/matrix-sdk-crypto-wasm) from 18.9.2 to 19.3.1.
- [Release notes](https://github.com/matrix-org/matrix-sd
- [github_commits] memoai27/password-vault: Integrate fo's crypto module (VaultCrypto, EncryptedBackup, BackupJson) + Bouncy Castle, drop CryptoPackageMarker
  - https://github.com/memoai27/password-vault/commit/55d4ba4a83c9abb9a656f128e4c369e0171beb17
  - date: 2026-12-24T11:04:54.000Z (commit committer date (forgeable; push date not exposed))
  - matched: nothing exact
  - relation: unclassified (suggested: LATER_THAN_CLAIM)
  - snippet: Integrate fo's crypto module (VaultCrypto, EncryptedBackup, BackupJson) + Bouncy Castle, drop CryptoPackageMarker

- VaultCrypto.kt: Argon2id via Bouncy Castle, AES-256-GCM, Keystore + biometric DEK wrap
- EncryptedBackup.kt: encrypted BK1 
- [github_commits] reuteras/MacBook-lock: deps: bump github.com/apple/swift-crypto from 5.2.0 to 5.3.0
  - https://github.com/reuteras/MacBook-lock/commit/08e25348bb6f9e2b4e8d7f627bf44add02186776
  - date: 2026-12-23T16:25:09.000Z (commit committer date (forgeable; push date not exposed))
  - matched: nothing exact
  - relation: unclassified (suggested: LATER_THAN_CLAIM)
  - snippet: deps: bump github.com/apple/swift-crypto from 5.2.0 to 5.3.0

Bumps [github.com/apple/swift-crypto](https://github.com/apple/swift-crypto) from 5.2.0 to 5.3.0.
- [Release notes](https://github.com/apple/swift-crypto/releases)
- [Commits](ht
- [github_commits] caymanlogistic-crypto/dltk-v3-server: Fit IP month tables and simplify rent report notes (#365)
  - https://github.com/caymanlogistic-crypto/dltk-v3-server/commit/071bc39818d9c7f0b8000e911068dacf10ef77f8
  - date: 2026-12-21T01:09:09.000+03:00 (commit committer date (forgeable; push date not exposed))
  - matched: nothing exact
  - relation: unclassified (suggested: UNCERTAIN_NEEDS_HUMAN)
  - snippet: Fit IP month tables and simplify rent report notes (#365)

Co-authored-by: caymanlogistic-crypto <251781345+caymanlogistic-crypto@users.noreply.github.com>
- [github_commits] samcat116/strato: deps(deps): bump github.com/apple/swift-crypto in /agent
  - https://github.com/samcat116/strato/commit/abe5f3788760c78287fc90d352efdf0f0d8433e2
  - date: 2026-12-23T11:51:39.000Z (commit committer date (forgeable; push date not exposed))
  - matched: nothing exact
  - relation: unclassified (suggested: LATER_THAN_CLAIM)
  - snippet: deps(deps): bump github.com/apple/swift-crypto in /agent

Bumps [github.com/apple/swift-crypto](https://github.com/apple/swift-crypto) from 5.2.0 to 5.4.0.
- [Release notes](https://github.com/apple/swift-crypto/releases)
- [Commits](https:
- [github_commits] mycaravam-crypto/ado-devops: build(deps): bump mycaravam-crypto/docwizz
  - https://github.com/mycaravam-crypto/ado-devops/commit/288478ccb80e93a9543860087f7629e90130bc1a
  - date: 2026-12-14T16:55:25.000Z (commit committer date (forgeable; push date not exposed))
  - matched: nothing exact
  - relation: unclassified (suggested: UNCERTAIN_NEEDS_HUMAN)
  - snippet: build(deps): bump mycaravam-crypto/docwizz

Bumps the actions group with 1 update: [mycaravam-crypto/docwizz](https://github.com/mycaravam-crypto/docwizz).


Updates `mycaravam-crypto/docwizz` from 0.7.143 to 0.7.146
- [Release notes](https
- [github_commits] CosmosPay/CosmosPay-Developer-Platform: chore: Bump @ton/crypto from 3.3.0 to 4.0.0
  - https://github.com/CosmosPay/CosmosPay-Developer-Platform/commit/e12d781c818b26e10882502a160b8a15c6d6c0a0
  - date: 2026-12-12T23:53:11.000Z (commit committer date (forgeable; push date not exposed))
  - matched: nothing exact
  - relation: unclassified (suggested: UNCERTAIN_NEEDS_HUMAN)
  - snippet: chore: Bump @ton/crypto from 3.3.0 to 4.0.0

Bumps [@ton/crypto](https://github.com/ton-org/ton-crypto) from 3.3.0 to 4.0.0.
- [Release notes](https://github.com/ton-org/ton-crypto/releases)
- [Commits](https://github.com/ton-org/ton-crypto
- [github_commits] huggingface/swift-xet: Bump github.com/apple/swift-crypto from 4.2.0 to 4.5.2 (#37)
  - https://github.com/huggingface/swift-xet/commit/bfe43f76fbcb2d055afaf9f15a9107335a551d8e
  - date: 2026-12-21T12:23:41.000-08:00 (commit committer date (forgeable; push date not exposed))
  - matched: nothing exact
  - relation: unclassified (suggested: UNCERTAIN_NEEDS_HUMAN)
  - snippet: Bump github.com/apple/swift-crypto from 4.2.0 to 4.5.2 (#37)

Bumps [github.com/apple/swift-crypto](https://github.com/apple/swift-crypto) from 4.2.0 to 4.5.2.
- [Release notes](https://github.com/apple/swift-crypto/releases)
- [Commits](ht
- [github_commits] shrincsnet/shrincs.review: baseline(R4): pin anthropics/crypto-notes 000002-fast-p521-p384 (211 blobs) & 6 graph nodes (#149814)
  - https://github.com/shrincsnet/shrincs.review/commit/c9b9f89751986b6e71e26e9369cd0cbeaf46b3ae
  - date: 2026-12-22T16:35:56.000-05:00 (commit committer date (forgeable; push date not exposed))
  - matched: identifier:crypto-notes
  - relation: unclassified (suggested: UNCERTAIN_NEEDS_HUMAN)
  - snippet: baseline(R4): pin anthropics/crypto-notes 000002-fast-p521-p384 (211 blobs) & 6 graph nodes (#149814)

baseline(R4): pin anthropics/crypto-notes 000002-fast-p521-p384 (211 blobs) and add 6 graph nodes

- Add PIN-R4-anthropic-000002 pinning 
- [github_commits] bit-admin/Yanhekt-AutoSlides: 26.06 docs: crypto notes follow 26.02; web MD5 through node:crypto under nodejs_compat, campus sign-in payload crypto in
  - https://github.com/bit-admin/Yanhekt-AutoSlides/commit/dd42463de317a8568170c105127c0bdeea7e4877
  - date: 2026-12-13T22:25:58.000+08:00 (commit committer date (forgeable; push date not exposed))
  - matched: nothing exact
  - relation: unclassified (suggested: UNCERTAIN_NEEDS_HUMAN)
  - snippet: 26.06 docs: crypto notes follow 26.02; web MD5 through node:crypto under nodejs_compat, campus sign-in payload crypto in campusSso/casPayloads.ts

Co-Authored-By: Claude Opus 5.5 <noreply@anthropic.com>
- [github_commits] brennanMKE/Belfry: #0121 Notes: swift-crypto request opened (apple/swift-crypto#514)
  - https://github.com/brennanMKE/Belfry/commit/d3fe8604dda18bcf7ce6f3ebbe37d9da39ecf6c9
  - date: 2026-12-12T19:09:44.000-08:00 (commit committer date (forgeable; push date not exposed))
  - matched: nothing exact
  - relation: unclassified (suggested: UNCERTAIN_NEEDS_HUMAN)
  - snippet: #0121 Notes: swift-crypto request opened (apple/swift-crypto#514)

Co-Authored-By: Claude Opus 5.5 <noreply@anthropic.com>
- [github_commits] shrincsnet/shrincs.review: TASK-947709 lead-research: node refuses odd-y crypto-notes P-521 keys
  - https://github.com/shrincsnet/shrincs.review/commit/f8fe9f327de5a4113e61a973c279e6074d7774e8
  - date: 2026-12-23T10:00:26.000-06:00 (commit committer date (forgeable; push date not exposed))
  - matched: identifier:crypto-notes
  - relation: unclassified (suggested: LATER_THAN_CLAIM)
  - snippet: TASK-947709 lead-research: node refuses odd-y crypto-notes P-521 keys

Answer to the follow-up on GRV-117933: yes, the node's x-only P-521 key
decoder refuses every odd-y key from the crypto-notes example, because such
keys start with 0x0
- [github_commits] eric-musliner/identicon-kit: Bump github.com/apple/swift-crypto from 5.2.0 to 5.4.0
  - https://github.com/eric-musliner/identicon-kit/commit/5ad2c69f59ec086bb835c2a2d6c7a68cf69b5c83
  - date: 2026-12-21T15:43:46.000Z (commit committer date (forgeable; push date not exposed))
  - matched: nothing exact
  - relation: unclassified (suggested: UNCERTAIN_NEEDS_HUMAN)
  - snippet: Bump github.com/apple/swift-crypto from 5.2.0 to 5.4.0

Bumps [github.com/apple/swift-crypto](https://github.com/apple/swift-crypto) from 5.2.0 to 5.4.0.
- [Release notes](https://github.com/apple/swift-crypto/releases)
- [Commits](https://
- [github_commits] Manoj-2424150118/Wokie: build(deps): bump com.google.crypto.tink:tink-android
  - https://github.com/Manoj-2424150118/Wokie/commit/a2df20690310e4e1becd08ae8c98b093524b6798
  - date: 2026-12-19T08:40:21.000Z (commit committer date (forgeable; push date not exposed))
  - matched: nothing exact
  - relation: unclassified (suggested: UNCERTAIN_NEEDS_HUMAN)
  - snippet: build(deps): bump com.google.crypto.tink:tink-android

Bumps [com.google.crypto.tink:tink-android](https://github.com/tink-crypto/tink-java) from 1.8.0 to 1.24.0.
- [Release notes](https://github.com/tink-crypto/tink-java/releases)
- [Commi
- [github_commits] owasp-dep-scan/dep-scan: Move the report, schema and tool pins for the crypto view
  - https://github.com/owasp-dep-scan/dep-scan/commit/600c953690f4fd631b5faa6a17361aeff7db9697
  - date: 2026-12-16T05:22:59.000Z (commit committer date (forgeable; push date not exposed))
  - matched: nothing exact
  - relation: unclassified (suggested: UNCERTAIN_NEEDS_HUMAN)
  - snippet: Move the report, schema and tool pins for the crypto view

The report document gained its crypto key, the schema registry its crypto and list_crypto schemas, and the MCP server its twenty-second tool; the exact-set pins name them. One memor
- [github_commits] tahmaamin333-crypto/teachers-hub: Merge pull request #43 from tahmaamin333-crypto/tahmaamin333-crypto-patch-14
  - https://github.com/tahmaamin333-crypto/teachers-hub/commit/db87ed039b97e85d5037a6fb78d7d0ec900871e6
  - date: 2026-12-13T15:11:39.000+02:00 (commit committer date (forgeable; push date not exposed))
  - matched: nothing exact
  - relation: unclassified (suggested: UNCERTAIN_NEEDS_HUMAN)
  - snippet: Merge pull request #43 from tahmaamin333-crypto/tahmaamin333-crypto-patch-14

notes: تصحيح صفحة المذكرة في تحويل الروابط المباشرة
- [github_commits] tahmaamin333-crypto/teachers-hub: Merge pull request #40 from tahmaamin333-crypto/tahmaamin333-crypto-patch-11
  - https://github.com/tahmaamin333-crypto/teachers-hub/commit/613f60ef0d3453e74580cf258bc617fb43767527
  - date: 2026-12-13T14:39:47.000+02:00 (commit committer date (forgeable; push date not exposed))
  - matched: nothing exact
  - relation: unclassified (suggested: UNCERTAIN_NEEDS_HUMAN)
  - snippet: Merge pull request #40 from tahmaamin333-crypto/tahmaamin333-crypto-patch-11

notes: روابط تحميل مباشرة للمذكرات بدل صفحة المادة
- [github_commits] Optum/openid-client-server: Bump crypto-random-string from 3.3.1 to 6.0.0
  - https://github.com/Optum/openid-client-server/commit/1ebe4f602ffae3e64f02805c26ef2fb97a8f8241
  - date: 2026-12-14T15:57:02.000Z (commit committer date (forgeable; push date not exposed))
  - matched: nothing exact
  - relation: unclassified (suggested: UNCERTAIN_NEEDS_HUMAN)
  - snippet: Bump crypto-random-string from 3.3.1 to 6.0.0

Bumps [crypto-random-string](https://github.com/sindresorhus/crypto-random-string) from 3.3.1 to 6.0.0.
- [Release notes](https://github.com/sindresorhus/crypto-random-string/releases)
- [Commi
- [github_commits] Solizardking/Crust: Add crust note: crypto-notes-style SVM research notes (crust-svm-research/v1)
  - https://github.com/Solizardking/Crust/commit/ce969714596569f28b15ec843503615b96e008ee
  - date: 2026-12-22T21:45:33.000Z (commit committer date (forgeable; push date not exposed))
  - matched: identifier:crypto-notes
  - relation: unclassified (suggested: UNCERTAIN_NEEDS_HUMAN)
  - snippet: Add crust note: crypto-notes-style SVM research notes (crust-svm-research/v1)

crust note init/check/validate package a Solana/SVM research note in the
format of Anthropic's crypto-notes (README claim/proved/trusted/check
sections, a genera
- [github_commits] tahmaamin333-crypto/teachers-hub: Merge pull request #41 from tahmaamin333-crypto/tahmaamin333-crypto-patch-12
  - https://github.com/tahmaamin333-crypto/teachers-hub/commit/de24f4449977edd05c0493200c3213bc965233be
  - date: 2026-12-13T14:44:44.000+02:00 (commit committer date (forgeable; push date not exposed))
  - matched: nothing exact
  - relation: unclassified (suggested: UNCERTAIN_NEEDS_HUMAN)
  - snippet: Merge pull request #41 from tahmaamin333-crypto/tahmaamin333-crypto-patch-12

notes: تشغيل تحويل الروابط المباشرة (اللوب اللي كان اتشال)
- [github_commits] cslib-community/cslib-frontier: feat(Crypto/MPC/DPF): add concrete bounds, finite-control lifts, and separations (#17240)
  - https://github.com/cslib-community/cslib-frontier/commit/ae7c7d649d3b517330de95acc6f1c497e2c93a95
  - date: 2026-12-15T04:27:21.000Z (commit committer date (forgeable; push date not exposed))
  - matched: nothing exact
  - relation: unclassified (suggested: UNCERTAIN_NEEDS_HUMAN)
  - snippet: feat(Crypto/MPC/DPF): add concrete bounds, finite-control lifts, and separations (#17240)

* feat(Crypto/MPC): add concrete DPF bounds, finite-control lifts, and separations

* fix(Crypto/MPC/DPF): use simp only for non-terminal simps in Co
- [github_commits] neb-abera/aberatech-app: build(deps): bump github.com/apple/swift-crypto
  - https://github.com/neb-abera/aberatech-app/commit/f5f98925c087ab382668312a97d5888aad0e709f
  - date: 2026-12-20T13:23:16.000Z (commit committer date (forgeable; push date not exposed))
  - matched: nothing exact
  - relation: unclassified (suggested: UNCERTAIN_NEEDS_HUMAN)
  - snippet: build(deps): bump github.com/apple/swift-crypto

Bumps the swift group in /Packages/AberaCore with 1 update: [github.com/apple/swift-crypto](https://github.com/apple/swift-crypto).


Updates `github.com/apple/swift-crypto` from 5.2.0 to 5.3
- [github_commits] krille-chan/fluffychat: build: (deps): bump com.google.crypto.tink:tink-android in /android
  - https://github.com/krille-chan/fluffychat/commit/4266149aa4629b25c94d4b0460327db01ba38a9d
  - date: 2026-12-23T07:22:14.000Z (commit committer date (forgeable; push date not exposed))
  - matched: nothing exact
  - relation: unclassified (suggested: LATER_THAN_CLAIM)
  - snippet: build: (deps): bump com.google.crypto.tink:tink-android in /android

Bumps [com.google.crypto.tink:tink-android](https://github.com/tink-crypto/tink-java) from 1.23.0 to 1.24.0.
- [Release notes](https://github.com/tink-crypto/tink-java/rel
- [github_commits] tahmaamin333-crypto/teachers-hub: Merge pull request #42 from tahmaamin333-crypto/tahmaamin333-crypto-patch-13
  - https://github.com/tahmaamin333-crypto/teachers-hub/commit/22651b31020194f2cf3bd0c0fed660c21dbd69cc
  - date: 2026-12-13T14:51:56.000+02:00 (commit committer date (forgeable; push date not exposed))
  - matched: nothing exact
  - relation: unclassified (suggested: UNCERTAIN_NEEDS_HUMAN)
  - snippet: Merge pull request #42 from tahmaamin333-crypto/tahmaamin333-crypto-patch-13

notes: تبطيء الطلبات على مذكراتي (7 ثواني) ورفع سقف التحويل لـ160
- [github_commits] sarooo17/event-intelligence: feat(crypto): integrate explicit policy-bound historical verification and renewal (#480)
  - https://github.com/sarooo17/event-intelligence/commit/f8003a70e6f55c678a55d24212e1749a6c9beecb
  - date: 2026-12-07T23:19:18.000+01:00 (commit committer date (forgeable; push date not exposed))
  - matched: nothing exact
  - relation: unclassified (suggested: UNCERTAIN_NEEDS_HUMAN)
  - snippet: feat(crypto): integrate explicit policy-bound historical verification and renewal (#480)

* feat(crypto): explicitly select policy-bound historical and authority verification

* feat(crypto): require one selected profile across historical r
- [github_commits] sarooo17/event-intelligence: docs(crypto): extend pinned archive and inherited-crypto inventory (#468)
  - https://github.com/sarooo17/event-intelligence/commit/431604fa75ba84ab00609aabb4398ff24f1db8be
  - date: 2026-12-07T13:56:17.000+01:00 (commit committer date (forgeable; push date not exposed))
  - matched: nothing exact
  - relation: unclassified (suggested: UNCERTAIN_NEEDS_HUMAN)
  - snippet: docs(crypto): extend pinned archive and inherited-crypto inventory (#468)

* fix(inventory): include Go oracle and deployment authentication candidates

* test(inventory): pin Go oracle and deployment configuration coverage

* docs(crypto):
- [github_commits] thomwiggers/isitpq.com: Go: groups from 1.26 and the crypto packages (#311)
  - https://github.com/thomwiggers/isitpq.com/commit/202da3fe122402e18ca9466f07eef72958a2ea06df295968c3739a3c51c174de
  - date: 2026-12-22T09:45:04.000Z (commit committer date (forgeable; push date not exposed))
  - matched: nothing exact
  - relation: unclassified (suggested: UNCERTAIN_NEEDS_HUMAN)
  - snippet: Go: groups from 1.26 and the crypto packages (#311)

<!-- claude-projects-attribution: {"github_login":"thomwiggers"} -->
_Requested by **Thom** · [project
thread](https://claude.ai/code/project/chan_01KRkKGno5aYBRb77AqPzWBU?thread=cmsg_01K
- [github_commits] lopchanmilan03-crypto/VAT-TAX-Sample: Add visible Save button to IRD and VAT prep notes.
  - https://github.com/lopchanmilan03-crypto/VAT-TAX-Sample/commit/99d8d29a17e525cf8fac033c4f4b450ff1ef1c1a
  - date: 2026-12-12T14:19:46.000Z (commit committer date (forgeable; push date not exposed))
  - matched: nothing exact
  - relation: unclassified (suggested: UNCERTAIN_NEEDS_HUMAN)
  - snippet: Add visible Save button to IRD and VAT prep notes.

Keep auto-persist to localStorage, and show intentional Save with
Saved / Saved just now feedback so notes feel saved.

Co-authored-by: lopchanmilan03-crypto <lopchanmilan03-crypto@users.n
- [github_commits] MineraleYT/galaxy-connect: Bump github.com/apple/swift-crypto from 5.2.0 to 5.4.0
  - https://github.com/MineraleYT/galaxy-connect/commit/18a050bc4d13bc6ae94d59a8cd3f028ccdac1fd9
  - date: 2026-12-21T13:18:13.000Z (commit committer date (forgeable; push date not exposed))
  - matched: nothing exact
  - relation: unclassified (suggested: UNCERTAIN_NEEDS_HUMAN)
  - snippet: Bump github.com/apple/swift-crypto from 5.2.0 to 5.4.0

Bumps [github.com/apple/swift-crypto](https://github.com/apple/swift-crypto) from 5.2.0 to 5.4.0.
- [Release notes](https://github.com/apple/swift-crypto/releases)
- [Commits](https://
- [github_commits] oddbench-org/kamori: kamori-crypto: certificate succession, the recipient limit and the account of a device id (#25)
  - https://github.com/oddbench-org/kamori/commit/b0cda98db7ef45229cd3c937230222c3b4152d496bd58fad1847123d147807a8
  - date: 2026-12-22T21:05:56.000+04:00 (commit committer date (forgeable; push date not exposed))
  - matched: nothing exact
  - relation: unclassified (suggested: UNCERTAIN_NEEDS_HUMAN)
  - snippet: kamori-crypto: certificate succession, the recipient limit and the account of a device id (#25)

* kamori-crypto: the codes and bounds of keys and membership

* kamori-crypto: notes on the chain mismatch code

* kamori-crypto: the successio
- [github_commits] ssahilkhan/getitdone: feat: working encrypted notes app - new crypto/keyring core, vault, notes/reminders/Gmail/sync/backup, route protection
  - https://github.com/ssahilkhan/getitdone/commit/f65d3de21e557728dd0f7e1b0b6ce79803d103be
  - date: 2026-12-17T12:37:03.000+05:30 (commit committer date (forgeable; push date not exposed))
  - matched: nothing exact
  - relation: unclassified (suggested: UNCERTAIN_NEEDS_HUMAN)
  - snippet: feat: working encrypted notes app - new crypto/keyring core, vault, notes/reminders/Gmail/sync/backup, route protection

Rewrites the non-functional crypto and persistence layers (any password unlocked, writes failed),
fixes all TypeScript 
- [github_commits] T0PSH31F/NFP: feat(layer-77,layer-71): isolate each autonomous agent into its own EverOS project folder
  - https://github.com/T0PSH31F/NFP/commit/a9d6470d091541e55bf0d3acd99b3f656bc9b221
  - date: 2026-12-20T22:49:33.000-08:00 (commit committer date (forgeable; push date not exposed))
  - matched: nothing exact
  - relation: unclassified (suggested: UNCERTAIN_NEEDS_HUMAN)
  - snippet: feat(layer-77,layer-71): isolate each autonomous agent into its own EverOS project folder

Each agent (crypto, promo, freelance, storefront/portfolio, books/affiliates)
now owns a dedicated ~/Notes/EverOS/projects/<agent>/ directory with
mi
- [github_commits] matter-js/matter.js: chore(deps): Bump react-native-quick-crypto from 1.1.10 to 1.1.11 (#5185)
  - https://github.com/matter-js/matter.js/commit/a22d0bf9274acc4441596989409d763829739cf1
  - date: 2026-12-21T10:20:55.000+01:00 (commit committer date (forgeable; push date not exposed))
  - matched: nothing exact
  - relation: unclassified (suggested: UNCERTAIN_NEEDS_HUMAN)
  - snippet: chore(deps): Bump react-native-quick-crypto from 1.1.10 to 1.1.11 (#5185)

Bumps [react-native-quick-crypto](https://github.com/margelo/react-native-quick-crypto) from 1.1.10 to 1.1.11.
- [Release notes](https://github.com/margelo/react-nat
- [github_commits] sarooo17/event-intelligence: feat(crypto): bind exact policy revision in a separate private evidence profile (#478)
  - https://github.com/sarooo17/event-intelligence/commit/14f3fb834657911cc9e37dbaed8ba68636b983dd
  - date: 2026-12-07T21:15:35.000+01:00 (commit committer date (forgeable; push date not exposed))
  - matched: nothing exact
  - relation: unclassified (suggested: UNCERTAIN_NEEDS_HUMAN)
  - snippet: feat(crypto): bind exact policy revision in a separate private evidence profile (#478)

* feat(crypto): add explicitly selected private policy-revision-bound evidence profile

* test(crypto): reject policy revision replay and cross-profile 
- [github_commits] BoundaryML/baml: feat(crypto): add HmacSha256 and RsaSha256 to baml.crypto (#6120)
  - https://github.com/BoundaryML/baml/commit/c67b5acca59eaa4fa5b722ead7bfe1ba8f460914
  - date: 2026-12-21T19:12:43.000Z (commit committer date (forgeable; push date not exposed))
  - matched: nothing exact
  - relation: unclassified (suggested: UNCERTAIN_NEEDS_HUMAN)
  - snippet: feat(crypto): add HmacSha256 and RsaSha256 to baml.crypto (#6120)

Stacked on #6119.

## Why

BAML programs could compute SHA-256 hashes and AEAD ciphers in
`baml.crypto`, but had no keyed HMAC-SHA256 or RSA PKCS#1 v1.5 SHA-256
signing — th
- [github_commits] AutomatestHQ/shaft: build(deps): bump com.google.crypto.tink:tink-awskms in /
  - https://github.com/AutomatestHQ/shaft/commit/4d1554cc11e1c481506a38da546b0ddde260259d
  - date: 2026-11-23T22:44:56.000Z (commit committer date (forgeable; push date not exposed))
  - matched: nothing exact
  - relation: unclassified (suggested: UNCERTAIN_NEEDS_HUMAN)
  - snippet: build(deps): bump com.google.crypto.tink:tink-awskms in /

Bumps [com.google.crypto.tink:tink-awskms](https://github.com/tink-crypto/tink-java-awskms) in `/` from 2.0.0 to 2.2.0.


Updates `com.google.crypto.tink:tink-awskms` from 2.0.0 to 
- [github_commits] dalangdalang934/dalangdalang934.github.io: Add crypto-fx-converter, 6 pkg.go.dev modules, and crypto-quant-notes cross-links
  - https://github.com/dalangdalang934/dalangdalang934.github.io/commit/b06dd052894fedd19d5b085a11a92dbad272d40c
  - date: 2026-12-06T04:08:14.000+08:00 (commit committer date (forgeable; push date not exposed))
  - matched: nothing exact
  - relation: unclassified (suggested: UNCERTAIN_NEEDS_HUMAN)
  - snippet: Add crypto-fx-converter, 6 pkg.go.dev modules, and crypto-quant-notes cross-links
- [github_commits] cslib-community/cslib-frontier: feat(Crypto/MPC/Yao): add share-output Yao protocol with correctness and garbler privacy (#15558)
  - https://github.com/cslib-community/cslib-frontier/commit/ad52eef8374b5e8351147be9049a4af92cd448b3
  - date: 2026-12-16T00:37:29.000Z (commit committer date (forgeable; push date not exposed))
  - matched: nothing exact
  - relation: unclassified (suggested: UNCERTAIN_NEEDS_HUMAN)
  - snippet: feat(Crypto/MPC/Yao): add share-output Yao protocol with correctness and garbler privacy (#15558)

* feat(Crypto/MPC/ABY): add explicit Kolesnikov-Schneider ripple-carry adder and Y2A circuits

* refactor(Crypto/MPC/ABY): build RippleCircui
- [github_commits] PostHog/posthog-ios: chore(deps): bump github.com/apple/swift-crypto (#1159)
  - https://github.com/PostHog/posthog-ios/commit/0fc253832c504217d88e9ce696b30f8fd12e17d9
  - date: 2026-12-10T13:36:46.000+02:00 (commit committer date (forgeable; push date not exposed))
  - matched: nothing exact
  - relation: unclassified (suggested: UNCERTAIN_NEEDS_HUMAN)
  - snippet: chore(deps): bump github.com/apple/swift-crypto (#1159)

Bumps [github.com/apple/swift-crypto](https://github.com/apple/swift-crypto) from 4.2.0 to 4.5.2.
- [Release notes](https://github.com/apple/swift-crypto/releases)
- [Commits](https:/
- [github_commits] Lumysia/potoo: chore(deps): bump github.com/apple/swift-crypto from 5.2.0 to 5.3.0 (#264)
  - https://github.com/Lumysia/potoo/commit/084c862f3a0bf7e9f08bbefc84b1a64dec9243df
  - date: 2026-12-20T03:20:25.000-05:00 (commit committer date (forgeable; push date not exposed))
  - matched: nothing exact
  - relation: unclassified (suggested: UNCERTAIN_NEEDS_HUMAN)
  - snippet: chore(deps): bump github.com/apple/swift-crypto from 5.2.0 to 5.3.0 (#264)

Bumps [github.com/apple/swift-crypto](https://github.com/apple/swift-crypto) from 5.2.0 to 5.3.0.
- [Release notes](https://github.com/apple/swift-crypto/releases)

- [github_commits] wireapp/wire-apps-jvm-sdk: build(deps): Bump com.wire:core-crypto-jvm from 10.5.3 to 10.5.4 (#514)
  - https://github.com/wireapp/wire-apps-jvm-sdk/commit/ee22a35259fe0d40021544b10271d84f275ba7af
  - date: 2026-12-21T18:16:42.000+01:00 (commit committer date (forgeable; push date not exposed))
  - matched: nothing exact
  - relation: unclassified (suggested: UNCERTAIN_NEEDS_HUMAN)
  - snippet: build(deps): Bump com.wire:core-crypto-jvm from 10.5.3 to 10.5.4 (#514)

Bumps [com.wire:core-crypto-jvm](https://github.com/wireapp/core-crypto) from 10.5.3 to 10.5.4.
- [Release notes](https://github.com/wireapp/core-crypto/releases)
- [C
- [github_commits] dantun9090-crypto/phlab-0c310b4c: Laboratory wording across guides and product notes; keep the mandatory research-use statement intact; GLOW guide matches
  - https://github.com/dantun9090-crypto/phlab-0c310b4c/commit/be97ab94b1babf58f295e02e57578f3353e6653e
  - date: 2026-12-23T23:20:22.000Z (commit committer date (forgeable; push date not exposed))
  - matched: nothing exact
  - relation: unclassified (suggested: LATER_THAN_CLAIM)
  - snippet: Laboratory wording across guides and product notes; keep the mandatory research-use statement intact; GLOW guide matches the three-peptide product

Co-authored-by: dantun9090-crypto <267608025+dantun9090-crypto@users.noreply.github.com>
- [github_commits] johnefficacy-crypto/ccp-mainbuild-v1: Merge pull request #1507 from johnefficacy-crypto/feat/notes-img-1
  - https://github.com/johnefficacy-crypto/ccp-mainbuild-v1/commit/0778997bc5f22c63fd2df3c9a7bce80b0616f5ec
  - date: 2026-12-24T12:51:44.000+05:30 (commit committer date (forgeable; push date not exposed))
  - matched: nothing exact
  - relation: unclassified (suggested: LATER_THAN_CLAIM)
  - snippet: Merge pull request #1507 from johnefficacy-crypto/feat/notes-img-1

NOTES-IMG-1: photo and map block for topic notes
- [github_commits] ICICLE-ai/icicle-insights: Bump github.com/apple/swift-crypto
  - https://github.com/ICICLE-ai/icicle-insights/commit/856edc4558d4c939347abac6842b1925b3933ba8
  - date: 2026-12-07T20:51:06.000Z (commit committer date (forgeable; push date not exposed))
  - matched: nothing exact
  - relation: unclassified (suggested: UNCERTAIN_NEEDS_HUMAN)
  - snippet: Bump github.com/apple/swift-crypto

Bumps the swift group with 1 update in the / directory: [github.com/apple/swift-crypto](https://github.com/apple/swift-crypto).


Updates `github.com/apple/swift-crypto` from 4.5.2 to 5.2.0
- [Release not
- [github_commits] bordode/cloud9-assembly-index: File notes 70 and 72: CyberWarBench attack-assembly cost and Anthropic crypto notes (note 71 not filed)
  - https://github.com/bordode/cloud9-assembly-index/commit/166ebd327ebf1cbd34af0520f797cf6f49a6600b
  - date: 2026-12-23T21:14:38.000-07:00 (commit committer date (forgeable; push date not exposed))
  - matched: nothing exact
  - relation: unclassified (suggested: LATER_THAN_CLAIM)
  - snippet: File notes 70 and 72: CyberWarBench attack-assembly cost and Anthropic crypto notes (note 71 not filed)
- [github_commits] iwukyle1/qls-final-exam: Update crypto investment scenarios and notes
  - https://github.com/iwukyle1/qls-final-exam/commit/45c24bc529c7d11e0cc33de30886ea4fd3989c9b
  - date: 2026-12-23T23:28:35.000-06:00 (commit committer date (forgeable; push date not exposed))
  - matched: nothing exact
  - relation: unclassified (suggested: LATER_THAN_CLAIM)
  - snippet: Update crypto investment scenarios and notes
- [github_commits] CodeLinaro-mirror/le_qzephyr_zephyrproject-rtos_zephyr: doc: update release-notes about Mbed TLS and TF-PSA-Crypto update
  - https://github.com/CodeLinaro-mirror/le_qzephyr_zephyrproject-rtos_zephyr/commit/4320e36b9294c55b056f21c767d177d3fbf4dec2
  - date: 2026-11-26T08:16:08.000-05:00 (commit committer date (forgeable; push date not exposed))
  - matched: nothing exact
  - relation: unclassified (suggested: UNCERTAIN_NEEDS_HUMAN)
  - snippet: doc: update release-notes about Mbed TLS and TF-PSA-Crypto update

Update release-notes for Mbed TLS 4.1.2 and TF-PSA-Crypto 1.1.2.

Signed-off-by: Valerio Setti <vsetti@baylibre.com>
- [github_commits] johnefficacy-crypto/ccp-mainbuild-v1: Merge pull request #1514 from johnefficacy-crypto/feat/notes-gen-upsc-mains-gs2
  - https://github.com/johnefficacy-crypto/ccp-mainbuild-v1/commit/4993e645350049e4c55d0dd71e6a336817bf9b2e
  - date: 2026-12-24T14:27:49.000+05:30 (commit committer date (forgeable; push date not exposed))
  - matched: nothing exact
  - relation: unclassified (suggested: LATER_THAN_CLAIM)
  - snippet: Merge pull request #1514 from johnefficacy-crypto/feat/notes-gen-upsc-mains-gs2

notes(upsc-mains-gs2): 84 UPSC Mains revision notes
- [github_commits] johnefficacy-crypto/ccp-mainbuild-v1: Merge pull request #1510 from johnefficacy-crypto/feat/notes-gen-upsc-mains-gs4
  - https://github.com/johnefficacy-crypto/ccp-mainbuild-v1/commit/7f2e71b603e3ebfeb991b911ed7f17f9c243f8a9
  - date: 2026-12-24T13:28:06.000+05:30 (commit committer date (forgeable; push date not exposed))
  - matched: nothing exact
  - relation: unclassified (suggested: LATER_THAN_CLAIM)
  - snippet: Merge pull request #1510 from johnefficacy-crypto/feat/notes-gen-upsc-mains-gs4

notes(upsc-mains-gs4): 67 UPSC Mains revision notes
- [github_commits] cslib-community/cslib-frontier: feat(Crypto/MPC): hybrid-model GMW compiler step over (F_CT, F_Com, F_ZK^Ω) (#13925)
  - https://github.com/cslib-community/cslib-frontier/commit/117a62f23279c2a5ee642e9acf93d51522b94ee4
  - date: 2026-12-11T12:08:44.000Z (commit committer date (forgeable; push date not exposed))
  - matched: nothing exact
  - relation: unclassified (suggested: UNCERTAIN_NEEDS_HUMAN)
  - snippet: feat(Crypto/MPC): hybrid-model GMW compiler step over (F_CT, F_Com, F_ZK^Ω) (#13925)

* feat(Crypto/MPC): formalize malicious-secure GMW compiler in hybrid model

* refactor(Crypto/MPC): address R1 review for hybrid-model GMW compiler step

- [github_commits] Svyable/scoreboard: Docs: crypto-notes integration log (wave 1 + wave 2)
  - https://github.com/Svyable/scoreboard/commit/61a76516620502789dd3a42e91acd6ba9c91cea7
  - date: 2026-12-24T00:42:54.000Z (commit committer date (forgeable; push date not exposed))
  - matched: identifier:crypto-notes
  - relation: unclassified (suggested: LATER_THAN_CLAIM)
  - snippet: Docs: crypto-notes integration log (wave 1 + wave 2)

Per-note status with exact labels: 000133 integrated (#168 merged),
000010 Claims/Evidence integrated (#177 merged), 000054 PPAD boundary
marker as interface (#179), 000197/000198 min-en
- [github_commits] renangirardi/pantry-planner-mobile: chore: bump expo-crypto from 15.0.8 to 15.0.9
  - https://github.com/renangirardi/pantry-planner-mobile/commit/85cfbe6be734e9032e223481e0a5cbf8e320a04a
  - date: 2026-12-23T13:07:49.000Z (commit committer date (forgeable; push date not exposed))
  - matched: nothing exact
  - relation: unclassified (suggested: LATER_THAN_CLAIM)
  - snippet: chore: bump expo-crypto from 15.0.8 to 15.0.9

Bumps [expo-crypto](https://github.com/expo/expo/tree/HEAD/packages/expo-crypto) from 15.0.8 to 15.0.9.
- [Release notes](https://github.com/expo/expo/releases)
- [Changelog](https://github.com
- [github_commits] Sperax/sperax-crypto-mcp: chore(deps): bump @nirholas/universal-crypto-mcp
  - https://github.com/Sperax/sperax-crypto-mcp/commit/0c4fe2e4d4ef2ccdd83ea4cf9eb9d01ec2104906
  - date: 2026-12-05T22:03:07.000Z (commit committer date (forgeable; push date not exposed))
  - matched: nothing exact
  - relation: unclassified (suggested: UNCERTAIN_NEEDS_HUMAN)
  - snippet: chore(deps): bump @nirholas/universal-crypto-mcp

Bumps [@nirholas/universal-crypto-mcp](https://github.com/nirholas/universal-crypto-mcp) from `9139fda` to `4b0708e`.
- [Release notes](https://github.com/nirholas/universal-crypto-mcp/relea
- [github_commits] mycaravam-crypto/zirrus: build(deps): bump mycaravam-crypto/docwizz (#100)
  - https://github.com/mycaravam-crypto/zirrus/commit/bf32bd9cfd473e8b85be031f31cc2eb84f22328c
  - date: 2026-12-11T20:14:24.000Z (commit committer date (forgeable; push date not exposed))
  - matched: nothing exact
  - relation: unclassified (suggested: UNCERTAIN_NEEDS_HUMAN)
  - snippet: build(deps): bump mycaravam-crypto/docwizz (#100)

Bumps the actions group with 1 update: [mycaravam-crypto/docwizz](https://github.com/mycaravam-crypto/docwizz).


Updates `mycaravam-crypto/docwizz` from 0.7.144 to 0.7.146
- [Release notes
- [github_commits] Brent-Tunnicliff/uuid-versions: Bump github.com/apple/swift-crypto from 4.5.2 to 5.2.0
  - https://github.com/Brent-Tunnicliff/uuid-versions/commit/65c3c913bf0041ae039812147f793f5cda481643
  - date: 2026-12-18T05:25:34.000Z (commit committer date (forgeable; push date not exposed))
  - matched: nothing exact
  - relation: unclassified (suggested: UNCERTAIN_NEEDS_HUMAN)
  - snippet: Bump github.com/apple/swift-crypto from 4.5.2 to 5.2.0

Bumps [github.com/apple/swift-crypto](https://github.com/apple/swift-crypto) from 4.5.2 to 5.2.0.
- [Release notes](https://github.com/apple/swift-crypto/releases)
- [Commits](https://
- [github_commits] kprompt/kprompt-website: content: crypto inventory docs + 'Crypto agility for Kubernetes, gated' (CR-008) (#37)
  - https://github.com/kprompt/kprompt-website/commit/53e39b37a864cb11abb47142f7e499465206f4c8
  - date: 2026-12-06T10:29:50.000+03:00 (commit committer date (forgeable; push date not exposed))
  - matched: nothing exact
  - relation: unclassified (suggested: UNCERTAIN_NEEDS_HUMAN)
  - snippet: content: crypto inventory docs + 'Crypto agility for Kubernetes, gated' (CR-008) (#37)

* content: crypto inventory docs page and 'Crypto agility for Kubernetes, gated' post (CR-008)

Docs /docs/crypto, sidebar + llms-full entry, crypto row
- [github_commits] markramm/cascade-timeline-kb: investigation-conductor tick1215az: task trace-what-happened-to-crypto-matters-after-the-apr-7-2025-dag-memo done; crypt
  - https://github.com/markramm/cascade-timeline-kb/commit/e0728f7f59f140ed860161f619d5f5d40c54dc1a
  - date: 2026-12-15T17:34:27.000-05:00 (commit committer date (forgeable; push date not exposed))
  - matched: nothing exact
  - relation: unclassified (suggested: UNCERTAIN_NEEDS_HUMAN)
  - snippet: investigation-conductor tick1215az: task trace-what-happened-to-crypto-matters-after-the-apr-7-2025-dag-memo done; crypto-matters ledger, Storm and Samourai docket notes, Apr 7 memo canon entry rebuilt
- [github_commits] rpinho/claude-crypto-notes: Initial independent Lean 4 kernel audit of anthropics/crypto-notes (8/12 flagship notes + 223-note census)
  - https://github.com/rpinho/claude-crypto-notes/commit/e9ee03a3185d9e98e8e9736032d9b23c078f2bdb
  - date: 2026-12-22T17:03:06.000-05:00 (commit committer date (forgeable; push date not exposed))
  - matched: identifier:crypto-notes
  - relation: unclassified (suggested: UNCERTAIN_NEEDS_HUMAN)
  - snippet: Initial independent Lean 4 kernel audit of anthropics/crypto-notes (8/12 flagship notes + 223-note census)
- [github_commits] apache/james-project: [BUILD]: Bump com.google.crypto.tink:tink from 1.23.0 to 1.24.0
  - https://github.com/apache/james-project/commit/60541b1a54456980398414649fb3f1c27f364640
  - date: 2026-12-09T14:02:37.000+07:00 (commit committer date (forgeable; push date not exposed))
  - matched: nothing exact
  - relation: unclassified (suggested: UNCERTAIN_NEEDS_HUMAN)
  - snippet: [BUILD]: Bump com.google.crypto.tink:tink from 1.23.0 to 1.24.0

Bumps [com.google.crypto.tink:tink](https://github.com/tink-crypto/tink-java) from 1.23.0 to 1.24.0.
- [Release notes](https://github.com/tink-crypto/tink-java/releases)
- [Co
- [github_commits] johnefficacy-crypto/ccp-mainbuild-v1: Merge pull request #1508 from johnefficacy-crypto/feat/notes-gen-upsc-mains-gs3-economy
  - https://github.com/johnefficacy-crypto/ccp-mainbuild-v1/commit/c2fb1c26f0371fc375053cc71b889213a91730b0
  - date: 2026-12-24T13:27:49.000+05:30 (commit committer date (forgeable; push date not exposed))
  - matched: nothing exact
  - relation: unclassified (suggested: LATER_THAN_CLAIM)
  - snippet: Merge pull request #1508 from johnefficacy-crypto/feat/notes-gen-upsc-mains-gs3-economy

notes(upsc-mains-gs3-economy): 41 UPSC Mains revision notes
- [github_commits] Saifahmad-crypto/TheTarteeb: Merge pull request #54 from Saifahmad-crypto/notes-voice-pin-verify
  - https://github.com/Saifahmad-crypto/TheTarteeb/commit/e61d6bd198f1f8af5799d65caf3ed0a7023f7dc2
  - date: 2026-12-20T11:36:41.000+05:30 (commit committer date (forgeable; push date not exposed))
  - matched: nothing exact
  - relation: unclassified (suggested: UNCERTAIN_NEEDS_HUMAN)
  - snippet: Merge pull request #54 from Saifahmad-crypto/notes-voice-pin-verify

Notes checkbox preview + voice-note transcript
- [github_commits] Lumysia/burrow: chore(deps): bump github.com/apple/swift-crypto from 5.2.0 to 5.4.0 (#301)
  - https://github.com/Lumysia/burrow/commit/73c0b15c03e53724e17d8a2a155caf1957c85d4f
  - date: 2026-12-22T16:35:56.000+08:00 (commit committer date (forgeable; push date not exposed))
  - matched: nothing exact
  - relation: unclassified (suggested: UNCERTAIN_NEEDS_HUMAN)
  - snippet: chore(deps): bump github.com/apple/swift-crypto from 5.2.0 to 5.4.0 (#301)

Bumps [github.com/apple/swift-crypto](https://github.com/apple/swift-crypto) from 5.2.0 to 5.4.0.
- [Release notes](https://github.com/apple/swift-crypto/releases)

- [github_commits] pangkeng123/crypto-notes-four-gate-audit: Add four-gate audit of 22 selected crypto-notes
  - https://github.com/pangkeng123/crypto-notes-four-gate-audit/commit/b5f659fb03246ff394352fa5e457b808586468ad
  - date: 2026-12-24T13:52:56.000+08:00 (commit committer date (forgeable; push date not exposed))
  - matched: identifier:crypto-notes
  - relation: unclassified (suggested: LATER_THAN_CLAIM)
  - snippet: Add four-gate audit of 22 selected crypto-notes
- [github_commits] trustless-ai/lean-replay-watch: crypto-notes: add note 000009 (hash-based PPSS) to the weekly lane
  - https://github.com/trustless-ai/lean-replay-watch/commit/881349086f73fb0946553f33df052d36657fb120
  - date: 2026-12-23T15:07:44.000Z (commit committer date (forgeable; push date not exposed))
  - matched: identifier:crypto-notes
  - relation: unclassified (suggested: LATER_THAN_CLAIM)
  - snippet: crypto-notes: add note 000009 (hash-based PPSS) to the weekly lane

Three verdicts, as for 000011: its own check.sh proof stages, its own kernels stage
(with --all) and recompute-kit lean-kernel-replay over its 68 modules. It needs no
other
- [github_commits] darkhonor/maknae: build(deps): bump crypto-profile-awslc4 (#801)
  - https://github.com/darkhonor/maknae/commit/096dbff5d174bb058c152d35c0d3d0e65d57bedd
  - date: 2026-12-09T07:44:25.000+09:00 (commit committer date (forgeable; push date not exposed))
  - matched: nothing exact
  - relation: unclassified (suggested: UNCERTAIN_NEEDS_HUMAN)
  - snippet: build(deps): bump crypto-profile-awslc4 (#801)

Bumps the rustls-ecosystem group with 1 update in the / directory: [crypto-profile-awslc4](https://github.com/crypto-profile/crypto-profile).


Updates `crypto-profile-awslc4` from 0.10.2 to 0
- [github_commits] abobafloppovich-crypto/Heist4d: docs: v1.0 release notes
  - https://github.com/abobafloppovich-crypto/Heist4d/commit/873fe01742e77257eeacaf99140dc0fff210b444
  - date: 2026-12-03T11:31:27.000Z (commit committer date (forgeable; push date not exposed))
  - matched: nothing exact
  - relation: unclassified (suggested: UNCERTAIN_NEEDS_HUMAN)
  - snippet: docs: v1.0 release notes

Co-authored-by: abobafloppovich-crypto <abobafloppovich-crypto@users.noreply.github.com>
- [github_commits] ai-ecoverse/slicc: chore(deps): bump github.com/apple/swift-crypto
  - https://github.com/ai-ecoverse/slicc/commit/9f01c2464a38caa87d64fe18366dea8bafe997ee
  - date: 2026-12-04T18:22:24.000Z (commit committer date (forgeable; push date not exposed))
  - matched: nothing exact
  - relation: unclassified (suggested: UNCERTAIN_NEEDS_HUMAN)
  - snippet: chore(deps): bump github.com/apple/swift-crypto

Bumps [github.com/apple/swift-crypto](https://github.com/apple/swift-crypto) from 4.3.0 to 4.5.2.
- [Release notes](https://github.com/apple/swift-crypto/releases)
- [Commits](https://github.
- [github_commits] johnefficacy-crypto/ccp-mainbuild-v1: Merge pull request #1516 from johnefficacy-crypto/chore/notes-mains-hold
  - https://github.com/johnefficacy-crypto/ccp-mainbuild-v1/commit/95ba70b4090a61c9a68451682114c13070f004eb
  - date: 2026-12-24T15:27:50.000+05:30 (commit committer date (forgeable; push date not exposed))
  - matched: nothing exact
  - relation: unclassified (suggested: LATER_THAN_CLAIM)
  - snippet: Merge pull request #1516 from johnefficacy-crypto/chore/notes-mains-hold

notes(mains): hold lists for staged activation
- [github_commits] Ruslan591/weather-_Odessa: strategist: lessons v1, crypto orders notes
  - https://github.com/Ruslan591/weather-_Odessa/commit/ef508092682bc05d8d47f738b1fad5bf5fba4172
  - date: 2026-12-24T22:19:36.000+02:00 (commit committer date (forgeable; push date not exposed))
  - matched: nothing exact
  - relation: unclassified (suggested: LATER_THAN_CLAIM)
  - snippet: strategist: lessons v1, crypto orders notes
- [github_commits] moneimrahma/BlackScope: Merge pull request #83 from moneimrahma/crypto/findings-notes
  - https://github.com/moneimrahma/BlackScope/commit/1f41a358b28038025e8f7415b8a400c62b4682c1
  - date: 2026-12-22T13:13:47.000Z (commit committer date (forgeable; push date not exposed))
  - matched: nothing exact
  - relation: unclassified (suggested: UNCERTAIN_NEEDS_HUMAN)
  - snippet: Merge pull request #83 from moneimrahma/crypto/findings-notes

Keep notes and key sizes in the findings file, and name the sizes of the hybrid
- [github_commits] LarsEckart/java_playground: build(deps): Bump com.google.crypto.tink:tink from 1.23.0 to 1.24.0
  - https://github.com/LarsEckart/java_playground/commit/44607af10eb3850519209e268764926927a410c9
  - date: 2026-12-07T04:57:33.000+02:00 (commit committer date (forgeable; push date not exposed))
  - matched: nothing exact
  - relation: unclassified (suggested: UNCERTAIN_NEEDS_HUMAN)
  - snippet: build(deps): Bump com.google.crypto.tink:tink from 1.23.0 to 1.24.0

Bumps [com.google.crypto.tink:tink](https://github.com/tink-crypto/tink-java) from 1.23.0 to 1.24.0.
- [Release notes](https://github.com/tink-crypto/tink-java/releases)
-
- [github_commits] WACROFOO/day-trading-bot: Add crypto research notes: retail outcomes and French/EU constraints
  - https://github.com/WACROFOO/day-trading-bot/commit/b61ed9a1547a085cfeedf16dac01c2efebf75a53
  - date: 2026-11-25T09:32:31.000Z (commit committer date (forgeable; push date not exposed))
  - matched: nothing exact
  - relation: unclassified (suggested: UNCERTAIN_NEEDS_HUMAN)
  - snippet: Add crypto research notes: retail outcomes and French/EU constraints

Third of five notes for the crypto strategy community scan: BIS and AMF
evidence on retail crypto losses, liquidation and scam statistics, the
MiCA venues licensed for Fr
- [github_commits] johnefficacy-crypto/ccp-mainbuild-v1: Merge pull request #1416 from johnefficacy-crypto/feat/notes-gen-banking
  - https://github.com/johnefficacy-crypto/ccp-mainbuild-v1/commit/c23bcc2cdde47f790190d75c788ec03e2818885f
  - date: 2026-12-18T02:41:14.000+05:30 (commit committer date (forgeable; push date not exposed))
  - matched: nothing exact
  - relation: unclassified (suggested: UNCERTAIN_NEEDS_HUMAN)
  - snippet: Merge pull request #1416 from johnefficacy-crypto/feat/notes-gen-banking

notes(banking): 30 Wave 3 banking topic notes (NOTES-GEN-W3-BNK)
- [github_commits] RealFearTheReaper/ai-cryptanalysis-pqc-2027: Release v2.1.9: log Anthropic crypto-notes (222 notes) and House financial-sector PQC letter
  - https://github.com/RealFearTheReaper/ai-cryptanalysis-pqc-2027/commit/5531a84e3083f34fb213304d8ed7a451c0df92f6
  - date: 2026-12-24T14:00:10.000-05:00 (commit committer date (forgeable; push date not exposed))
  - matched: identifier:crypto-notes
  - relation: unclassified (suggested: LATER_THAN_CLAIM)
  - snippet: Release v2.1.9: log Anthropic crypto-notes (222 notes) and House financial-sector PQC letter
- [github_commits] hassankhodaiemehr/qtransitionlabs: Add classified guide to Anthropic crypto-notes (222 notes)
  - https://github.com/hassankhodaiemehr/qtransitionlabs/commit/43aac619b513a0cecd074fd88a43416b2f9364ac
  - date: 2026-12-23T18:40:45.000-07:00 (commit committer date (forgeable; push date not exposed))
  - matched: identifier:crypto-notes
  - relation: unclassified (suggested: LATER_THAN_CLAIM)
  - snippet: Add classified guide to Anthropic crypto-notes (222 notes)

Co-authored-by: Hassan Khodaiemehr <hassankhodaiemehr@gmail.com>
- [github_commits] johnefficacy-crypto/ccp-mainbuild-v1: Merge pull request #1370 from johnefficacy-crypto/feat/notes-gen-mgt
  - https://github.com/johnefficacy-crypto/ccp-mainbuild-v1/commit/f61649bcda8f5ae1d713fdd517e2b20053339c5d
  - date: 2026-12-14T17:14:18.000+05:30 (commit committer date (forgeable; push date not exposed))
  - matched: nothing exact
  - relation: unclassified (suggested: UNCERTAIN_NEEDS_HUMAN)
  - snippet: Merge pull request #1370 from johnefficacy-crypto/feat/notes-gen-mgt

notes: Management topic notes (64)
- [github_commits] johnefficacy-crypto/ccp-mainbuild-v1: Merge pull request #1368 from johnefficacy-crypto/feat/notes-gen-cost
  - https://github.com/johnefficacy-crypto/ccp-mainbuild-v1/commit/b8a1cdd59dabc9b47c76b9fb2cf7a07cf72485b5
  - date: 2026-12-14T17:14:10.000+05:30 (commit committer date (forgeable; push date not exposed))
  - matched: nothing exact
  - relation: unclassified (suggested: UNCERTAIN_NEEDS_HUMAN)
  - snippet: Merge pull request #1368 from johnefficacy-crypto/feat/notes-gen-cost

notes: Costing topic notes (39)
- [github_commits] eliottcassidy2000/abstract-structures: Record ordered crypto notes session 64
  - https://github.com/eliottcassidy2000/abstract-structures/commit/9c1082ae88dddaf66c6b3052764fa3ee1a877620
  - date: 2026-12-22T20:40:36.000-07:00 (commit committer date (forgeable; push date not exposed))
  - matched: nothing exact
  - relation: unclassified (suggested: UNCERTAIN_NEEDS_HUMAN)
  - snippet: Record ordered crypto notes session 64
- [github_commits] eliottcassidy2000/abstract-structures: Record ordered crypto notes session 63
  - https://github.com/eliottcassidy2000/abstract-structures/commit/5a8b964e92e5b74aa78cd417cea494e855c420fc
  - date: 2026-12-22T20:39:30.000-07:00 (commit committer date (forgeable; push date not exposed))
  - matched: nothing exact
  - relation: unclassified (suggested: UNCERTAIN_NEEDS_HUMAN)
  - snippet: Record ordered crypto notes session 63
- [github_commits] eliottcassidy2000/abstract-structures: Record ordered crypto notes session 62
  - https://github.com/eliottcassidy2000/abstract-structures/commit/7ed1d092255c427f88417148a11ec6b8705ff88e
  - date: 2026-12-22T20:38:22.000-07:00 (commit committer date (forgeable; push date not exposed))
  - matched: nothing exact
  - relation: unclassified (suggested: UNCERTAIN_NEEDS_HUMAN)
  - snippet: Record ordered crypto notes session 62
- [github_commits] eliottcassidy2000/abstract-structures: Record ordered crypto notes session 61
  - https://github.com/eliottcassidy2000/abstract-structures/commit/92f9e78786e234ec35be5c460d3f2ff1e638a20b
  - date: 2026-12-22T20:37:28.000-07:00 (commit committer date (forgeable; push date not exposed))
  - matched: nothing exact
  - relation: unclassified (suggested: UNCERTAIN_NEEDS_HUMAN)
  - snippet: Record ordered crypto notes session 61
- [github_commits] eliottcassidy2000/abstract-structures: Record ordered crypto notes session 60
  - https://github.com/eliottcassidy2000/abstract-structures/commit/78e45404dd73c47f7ba53c3671186e863b5d9adb
  - date: 2026-12-22T20:36:24.000-07:00 (commit committer date (forgeable; push date not exposed))
  - matched: nothing exact
  - relation: unclassified (suggested: UNCERTAIN_NEEDS_HUMAN)
  - snippet: Record ordered crypto notes session 60
- [github_commits] eliottcassidy2000/abstract-structures: Record ordered crypto notes session 59
  - https://github.com/eliottcassidy2000/abstract-structures/commit/cf84ec6bc9c9843b792a1f2a7439153be9ca71e2
  - date: 2026-12-22T20:35:24.000-07:00 (commit committer date (forgeable; push date not exposed))
  - matched: nothing exact
  - relation: unclassified (suggested: UNCERTAIN_NEEDS_HUMAN)
  - snippet: Record ordered crypto notes session 59
- [github_commits] eliottcassidy2000/abstract-structures: Record ordered crypto notes session 58
  - https://github.com/eliottcassidy2000/abstract-structures/commit/1a5347f64ab2fbaeaf5b575c62f7fd36c07bce93
  - date: 2026-12-22T20:34:27.000-07:00 (commit committer date (forgeable; push date not exposed))
  - matched: nothing exact
  - relation: unclassified (suggested: UNCERTAIN_NEEDS_HUMAN)
  - snippet: Record ordered crypto notes session 58
- [github_commits] eliottcassidy2000/abstract-structures: Record ordered crypto notes session 57
  - https://github.com/eliottcassidy2000/abstract-structures/commit/863a24db3ae0db276bba353d99b39046a37cb3f2
  - date: 2026-12-22T20:33:30.000-07:00 (commit committer date (forgeable; push date not exposed))
  - matched: nothing exact
  - relation: unclassified (suggested: UNCERTAIN_NEEDS_HUMAN)
  - snippet: Record ordered crypto notes session 57
- [github_commits] eliottcassidy2000/abstract-structures: Record ordered crypto notes session 56
  - https://github.com/eliottcassidy2000/abstract-structures/commit/59744d1402ed69b3e98c4c4dd9f9e4ededdd6e73
  - date: 2026-12-22T20:32:25.000-07:00 (commit committer date (forgeable; push date not exposed))
  - matched: nothing exact
  - relation: unclassified (suggested: UNCERTAIN_NEEDS_HUMAN)
  - snippet: Record ordered crypto notes session 56
- [github_commits] eliottcassidy2000/abstract-structures: Record ordered crypto notes session 55
  - https://github.com/eliottcassidy2000/abstract-structures/commit/dc8265ba16c979b8b68a557ae1e1285c4d254df3
  - date: 2026-12-22T20:31:23.000-07:00 (commit committer date (forgeable; push date not exposed))
  - matched: nothing exact
  - relation: unclassified (suggested: UNCERTAIN_NEEDS_HUMAN)
  - snippet: Record ordered crypto notes session 55
- [github_commits] eliottcassidy2000/abstract-structures: Record ordered crypto notes session 54
  - https://github.com/eliottcassidy2000/abstract-structures/commit/76a383efc28fe8b5282a9ecf42bc6e411c56e961
  - date: 2026-12-22T20:30:27.000-07:00 (commit committer date (forgeable; push date not exposed))
  - matched: nothing exact
  - relation: unclassified (suggested: UNCERTAIN_NEEDS_HUMAN)
  - snippet: Record ordered crypto notes session 54
- [github_commits] eliottcassidy2000/abstract-structures: Record ordered crypto notes session 53
  - https://github.com/eliottcassidy2000/abstract-structures/commit/c17825789a5e3901c1f50aa4fc0bfcb1a89c0567
  - date: 2026-12-22T20:29:32.000-07:00 (commit committer date (forgeable; push date not exposed))
  - matched: nothing exact
  - relation: unclassified (suggested: UNCERTAIN_NEEDS_HUMAN)
  - snippet: Record ordered crypto notes session 53
- [github_commits] eliottcassidy2000/abstract-structures: Record ordered crypto notes session 52
  - https://github.com/eliottcassidy2000/abstract-structures/commit/1946d31e9e9e7b83948d1930152c92f2d7b2ec86
  - date: 2026-12-22T20:28:29.000-07:00 (commit committer date (forgeable; push date not exposed))
  - matched: nothing exact
  - relation: unclassified (suggested: UNCERTAIN_NEEDS_HUMAN)
  - snippet: Record ordered crypto notes session 52
- [github_commits] eliottcassidy2000/abstract-structures: Record ordered crypto notes session 51
  - https://github.com/eliottcassidy2000/abstract-structures/commit/258b5129873003fb6da95e09101e2a0ad69a71a5
  - date: 2026-12-22T20:27:42.000-07:00 (commit committer date (forgeable; push date not exposed))
  - matched: nothing exact
  - relation: unclassified (suggested: UNCERTAIN_NEEDS_HUMAN)
  - snippet: Record ordered crypto notes session 51
- [github_commits] eliottcassidy2000/abstract-structures: Record ordered crypto notes session 50
  - https://github.com/eliottcassidy2000/abstract-structures/commit/91ea0c550b8c86bdaf329d6a496ac950ea78b3ed
  - date: 2026-12-22T20:26:58.000-07:00 (commit committer date (forgeable; push date not exposed))
  - matched: nothing exact
  - relation: unclassified (suggested: UNCERTAIN_NEEDS_HUMAN)
  - snippet: Record ordered crypto notes session 50
- [github_commits] eliottcassidy2000/abstract-structures: Record ordered crypto notes session 49
  - https://github.com/eliottcassidy2000/abstract-structures/commit/c6b891514db13f44cc78e356cd436f4f7374e04d
  - date: 2026-12-22T20:26:14.000-07:00 (commit committer date (forgeable; push date not exposed))
  - matched: nothing exact
  - relation: unclassified (suggested: UNCERTAIN_NEEDS_HUMAN)
  - snippet: Record ordered crypto notes session 49
- [github_commits] eliottcassidy2000/abstract-structures: Record ordered crypto notes session 48
  - https://github.com/eliottcassidy2000/abstract-structures/commit/d1366d7ad4ea1bb55f8da8399a17601fe7acc595
  - date: 2026-12-22T20:25:29.000-07:00 (commit committer date (forgeable; push date not exposed))
  - matched: nothing exact
  - relation: unclassified (suggested: UNCERTAIN_NEEDS_HUMAN)
  - snippet: Record ordered crypto notes session 48
- [github_commits] eliottcassidy2000/abstract-structures: Record ordered crypto notes session 47
  - https://github.com/eliottcassidy2000/abstract-structures/commit/de9c71c6fc398b5fdec988725145314e89a28fc3
  - date: 2026-12-22T20:24:26.000-07:00 (commit committer date (forgeable; push date not exposed))
  - matched: nothing exact
  - relation: unclassified (suggested: UNCERTAIN_NEEDS_HUMAN)
  - snippet: Record ordered crypto notes session 47
- [github_commits] eliottcassidy2000/abstract-structures: Record ordered crypto notes session 46
  - https://github.com/eliottcassidy2000/abstract-structures/commit/24ff43cc1bce9301573780e90f5615c2e76d5da2
  - date: 2026-12-22T20:23:33.000-07:00 (commit committer date (forgeable; push date not exposed))
  - matched: nothing exact
  - relation: unclassified (suggested: UNCERTAIN_NEEDS_HUMAN)
  - snippet: Record ordered crypto notes session 46
- [github_commits] eliottcassidy2000/abstract-structures: Record ordered crypto notes session 45
  - https://github.com/eliottcassidy2000/abstract-structures/commit/08b9ed74840b2d3c1180416bfc24ec44797281dc
  - date: 2026-12-22T20:22:49.000-07:00 (commit committer date (forgeable; push date not exposed))
  - matched: nothing exact
  - relation: unclassified (suggested: UNCERTAIN_NEEDS_HUMAN)
  - snippet: Record ordered crypto notes session 45
- [github_commits] eliottcassidy2000/abstract-structures: Record ordered crypto notes session 44
  - https://github.com/eliottcassidy2000/abstract-structures/commit/759966ab7604ece2f1da111ba91a32255a5b36c4
  - date: 2026-12-22T20:22:03.000-07:00 (commit committer date (forgeable; push date not exposed))
  - matched: nothing exact
  - relation: unclassified (suggested: UNCERTAIN_NEEDS_HUMAN)
  - snippet: Record ordered crypto notes session 44
- [github_commits] eliottcassidy2000/abstract-structures: Record ordered crypto notes session 43
  - https://github.com/eliottcassidy2000/abstract-structures/commit/6c51c7d5eaed4e5b26b1a44f163e451356d24127
  - date: 2026-12-22T20:21:16.000-07:00 (commit committer date (forgeable; push date not exposed))
  - matched: nothing exact
  - relation: unclassified (suggested: UNCERTAIN_NEEDS_HUMAN)
  - snippet: Record ordered crypto notes session 43
- [github_commits] eliottcassidy2000/abstract-structures: Record ordered crypto notes session 42
  - https://github.com/eliottcassidy2000/abstract-structures/commit/cab6a2c02fb572e7645a8c833cdaf0432127239a
  - date: 2026-12-22T20:20:23.000-07:00 (commit committer date (forgeable; push date not exposed))
  - matched: nothing exact
  - relation: unclassified (suggested: UNCERTAIN_NEEDS_HUMAN)
  - snippet: Record ordered crypto notes session 42
- [github_commits] eliottcassidy2000/abstract-structures: Record ordered crypto notes session 41
  - https://github.com/eliottcassidy2000/abstract-structures/commit/3bb17a479cb942b13733cd0fcd71d3a3d13902e9
  - date: 2026-12-22T20:19:29.000-07:00 (commit committer date (forgeable; push date not exposed))
  - matched: nothing exact
  - relation: unclassified (suggested: UNCERTAIN_NEEDS_HUMAN)
  - snippet: Record ordered crypto notes session 41
- [github_commits] eliottcassidy2000/abstract-structures: Record ordered crypto notes session 39
  - https://github.com/eliottcassidy2000/abstract-structures/commit/631a572fc0ece3fa6eb0cad425e9d7931abd89e0
  - date: 2026-12-22T20:17:14.000-07:00 (commit committer date (forgeable; push date not exposed))
  - matched: nothing exact
  - relation: unclassified (suggested: UNCERTAIN_NEEDS_HUMAN)
  - snippet: Record ordered crypto notes session 39
- [github_commits] eliottcassidy2000/abstract-structures: Record ordered crypto notes session 38
  - https://github.com/eliottcassidy2000/abstract-structures/commit/74f4507c5e5a1719dc33531b79afcad153c557fb
  - date: 2026-12-22T20:16:28.000-07:00 (commit committer date (forgeable; push date not exposed))
  - matched: nothing exact
  - relation: unclassified (suggested: UNCERTAIN_NEEDS_HUMAN)
  - snippet: Record ordered crypto notes session 38
- [github_commits] eliottcassidy2000/abstract-structures: Record ordered crypto notes session 37
  - https://github.com/eliottcassidy2000/abstract-structures/commit/9d4fe95ceccded669ac6b31a73945eaf38a914fc
  - date: 2026-12-22T20:15:11.000-07:00 (commit committer date (forgeable; push date not exposed))
  - matched: nothing exact
  - relation: unclassified (suggested: UNCERTAIN_NEEDS_HUMAN)
  - snippet: Record ordered crypto notes session 37
- [github_commits] eliottcassidy2000/abstract-structures: Record ordered crypto notes session 36
  - https://github.com/eliottcassidy2000/abstract-structures/commit/2b26c5ca8c93f77c1be52c4acf6147f42a388594
  - date: 2026-12-22T20:14:12.000-07:00 (commit committer date (forgeable; push date not exposed))
  - matched: nothing exact
  - relation: unclassified (suggested: UNCERTAIN_NEEDS_HUMAN)
  - snippet: Record ordered crypto notes session 36
- [github_commits] eliottcassidy2000/abstract-structures: Record ordered crypto notes session 35
  - https://github.com/eliottcassidy2000/abstract-structures/commit/66057908d487f2fa6d91355ece50eddfbd7e04b9
  - date: 2026-12-22T20:13:18.000-07:00 (commit committer date (forgeable; push date not exposed))
  - matched: nothing exact
  - relation: unclassified (suggested: UNCERTAIN_NEEDS_HUMAN)
  - snippet: Record ordered crypto notes session 35
- [github_commits] eliottcassidy2000/abstract-structures: Record ordered crypto notes session 34
  - https://github.com/eliottcassidy2000/abstract-structures/commit/e6817d25454e318fc713220dc4b9aca64fd5746a
  - date: 2026-12-22T20:12:24.000-07:00 (commit committer date (forgeable; push date not exposed))
  - matched: nothing exact
  - relation: unclassified (suggested: UNCERTAIN_NEEDS_HUMAN)
  - snippet: Record ordered crypto notes session 34
- [github_commits] eliottcassidy2000/abstract-structures: Record ordered crypto notes session 33
  - https://github.com/eliottcassidy2000/abstract-structures/commit/9d56a9f343becfc04764d14f34875e7afc6ef053
  - date: 2026-12-22T20:11:00.000-07:00 (commit committer date (forgeable; push date not exposed))
  - matched: nothing exact
  - relation: unclassified (suggested: UNCERTAIN_NEEDS_HUMAN)
  - snippet: Record ordered crypto notes session 33
- [zenodo] Notes. A possible ancient migration of useful plants Westward in Asia
  - https://zenodo.org/records/16194129
  - date: 1921 (Zenodo publication date)
  - matched: nothing exact
  - relation: unclassified (suggested: UNCERTAIN_NEEDS_HUMAN)
  - snippet: (Uploaded by Plazi from the Biodiversity Heritage Library) No abstract provided.
- [zenodo] Tetanocera hyalipennis von Roser 1840
  - https://zenodo.org/records/17793529
  - date: 2024-12-31 (Zenodo publication date)
  - matched: nothing exact
  - relation: unclassified (suggested: UNCERTAIN_NEEDS_HUMAN)
  - snippet:    Tetanocera hyalipennis  von Roser, 1840   (Fig. 13)  Localities:  22:  3 &male;&male;  Notes: A common Eurasian hygrophilous and mesophilous species.  The first record for Bulgaria.  
- [zenodo] Unique ID Card Design for Personal Data Transaction
  - https://zenodo.org/records/21601856
  - date: 2015-08-25 (Zenodo publication date)
  - matched: nothing exact
  - relation: unclassified (suggested: UNCERTAIN_NEEDS_HUMAN)
  - snippet: Smart card  technology is successfully penetrating the youth market, this market provides  an opportunity to develop brand awareness and establish customer loyalty .Smart  card solutions are now being deployed that recognize this vulnerabil
- [zenodo] Homoneura limnea
  - https://zenodo.org/records/17793499
  - date: 2024-12-31 (Zenodo publication date)
  - matched: nothing exact
  - relation: unclassified (suggested: UNCERTAIN_NEEDS_HUMAN)
  - snippet:    Homoneura limnea  (Becker, 1895)   (Fig. 9)  Localities:  26:  1 &male;  Notes: European species of humid shaded habitats. Known from Bulgaria, but without published locality (see Hubenov 2021).  The first precisely located record for Bu
- [zenodo] Tetanocera arrogans Meigen 1830
  - https://zenodo.org/records/17793525
  - date: 2024-12-31 (Zenodo publication date)
  - matched: nothing exact
  - relation: unclassified (suggested: UNCERTAIN_NEEDS_HUMAN)
  - snippet:    Tetanocera arrogans  Meigen, 1830   (Fig. 12)  Localities:  22:  2 &male;&male;  Notes: Palaearctic hygrophilous and mesophilous species. Known from Bulgaria, but without published locality (see Hubenov 2021).  The first precisely locate
- [zenodo] Ogcodes guttatus A. Costa 1854
  - https://zenodo.org/records/17793487
  - date: 2024-12-31 (Zenodo publication date)
  - matched: nothing exact
  - relation: unclassified (suggested: UNCERTAIN_NEEDS_HUMAN)
  - snippet:    Ogcodes guttatus  A. Costa, 1854   (Fig. 8)  Localities:  15:  1 &male;  Notes: Known to occur in the Ethiopian, and Oriental regions as well but is apparently only rarely encountered. Its distribution from Italy through Greece to Turkey
- [zenodo] Opomyza petrei Mesnil 1934
  - https://zenodo.org/records/17793519
  - date: 2024-12-31 (Zenodo publication date)
  - matched: nothing exact
  - relation: unclassified (suggested: UNCERTAIN_NEEDS_HUMAN)
  - snippet:    Opomyza petrei  Mesnil, 1934   Localities:  22:  1 &male;  Notes: Known from the most of Europe. The distribution in eastern and southern Europe is insufficiently known due to lack of investigation. Published for the first time from Bulg
- [zenodo] Sepedon spinipes
  - https://zenodo.org/records/17793523
  - date: 2024-12-31 (Zenodo publication date)
  - matched: nothing exact
  - relation: unclassified (suggested: UNCERTAIN_NEEDS_HUMAN)
  - snippet:    Sepedon spinipes  (Scopoli, 1763)   Localities:  22:  1 &female; 
- [zenodo] The Growth of Crypto Currency in India: Its Challenges & Impacts on Legislation
  - https://zenodo.org/records/10444887
  - date: 2023-12-12 (Zenodo publication date)
  - matched: nothing exact
  - relation: unclassified (suggested: UNCERTAIN_NEEDS_HUMAN)
  - snippet:  In the past few years, more and more people in India have been using and investing in digital currencies like Bitcoin, Ethereum, and Ripple. The popularity of crypto currency has increased a lot. But, this growth has also brought some diff
- [zenodo] HackYourPhD : Profiles of young researchers of the #OpenScience generation
  - https://zenodo.org/records/3269714
  - date: 2014-08-31 (Zenodo publication date)
  - matched: nothing exact
  - relation: unclassified (suggested: UNCERTAIN_NEEDS_HUMAN)
  - snippet:  OpenScience means a set of initiatives that aim to create a more collaborative research, transparent and open to society. Free access (open access), open research data (open data), citizen science (citizen science) ... This term encompasse
- [crossref] SPHINCS+C: Compressing SPHINCS+ With (Almost) No Cost
  - https://doi.org/10.1109/sp46215.2023.10179381
  - date: 2023-05 (published)
  - matched: nothing exact
  - relation: unclassified (suggested: UNCERTAIN_NEEDS_HUMAN)
- [crossref] On Protecting SPHINCS+ Against Fault Attacks
  - https://doi.org/10.46586/tches.v2023.i2.80-114
  - date: 2023-03-06 (published)
  - matched: nothing exact
  - relation: unclassified (suggested: UNCERTAIN_NEEDS_HUMAN)
- [crossref] Quantum-Resistant Smart Contracts Using SPHINCS+
  - https://doi.org/10.1109/icmlas67792.2026.11483631
  - date: 2026-03-11 (published)
  - matched: nothing exact
  - relation: unclassified (suggested: UNCERTAIN_NEEDS_HUMAN)
- [crossref] MELCOR Validation Study on Sodium Pool Fire Model with Comparison to SPHINCS
  - https://doi.org/10.13182/t126-38033
  - date: 2022 (published)
  - matched: nothing exact
  - relation: unclassified (suggested: UNCERTAIN_NEEDS_HUMAN)
- [crossref] The Kupyna hash function application to SPHINCS+ signatures
  - https://doi.org/10.30837/rt.2019.3.198.17
  - date: 2019-10-25 (published)
  - matched: nothing exact
  - relation: unclassified (suggested: UNCERTAIN_NEEDS_HUMAN)
- [crossref] Quantum Oracle Construction for SPHINCS+ Hash Functions: A Dual-platform Benchmark Using PkTron Simulator and IBM Quantum Hardware
  - https://doi.org/10.2139/ssrn.7797418
  - date: 2026 (published)
  - matched: nothing exact
  - relation: unclassified (suggested: UNCERTAIN_NEEDS_HUMAN)
- [crossref] Incorporating Post-Quantum Cryptography (PQC) for Session Security An Exhaustive Evaluation of LMS/XMSS and SPHINCS+ for Quantum-Resistant Session Tokens
  - https://doi.org/10.2139/ssrn.6238526
  - date: 2026 (published)
  - matched: nothing exact
  - relation: unclassified (suggested: UNCERTAIN_NEEDS_HUMAN)
- [crossref] Optimizing SPHINCS+ for Low-Power Devices
  - https://doi.org/10.3390/electronics14173460
  - date: 2025-08-29 (published)
  - matched: nothing exact
  - relation: unclassified (suggested: UNCERTAIN_NEEDS_HUMAN)
- [crossref] Implementation Vulnerability Analysis: A case study on ChaCha of SPHINCS
  - https://doi.org/10.1109/ises50453.2020.00032
  - date: 2020-12 (published)
  - matched: nothing exact
  - relation: unclassified (suggested: UNCERTAIN_NEEDS_HUMAN)
- [crossref] SPHINCS+
  - https://doi.org/10.1007/978-3-030-57682-0_9
  - date: 2020-10-28 (published)
  - matched: nothing exact
  - relation: unclassified (suggested: UNCERTAIN_NEEDS_HUMAN)
- [primary_repo_readmes] anthropics/crypto-notes README
  - https://github.com/anthropics/crypto-notes
  - date: unknown (current README (undated; check commit history))
  - matched: identifier:crypto-notes
  - relation: RELATED_BUT_DIFFERENT — The source repository itself; this demo audits the headline against its own caveats, not priority.
  - snippet: # crypto-notes

## What was NOT checked

- private repositories and off-index work (chats, posts, blogs)
- whether neighbouring or general results imply this value (human judgement)
- proof correctness beyond any checker rerun reported above
- GitHub code search (requires authentication) unless listed as run
- commit diffs (commit search covers messages only)
- github_code: not_run requires authentication; not run in this mode
- gitlab_projects: error Rate limit exceeded; see https://docs.gitlab.com/user/gitlab_com/rate_limits/ for more details  (rate limited; hard stop for this provider this run)

Prepared with AI assistance. This tool does not prove mathematics and never declares priority.
