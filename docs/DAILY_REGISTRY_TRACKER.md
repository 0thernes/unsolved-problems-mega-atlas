# Daily External Open-Problem Registry & Left-to-Solve Tracker (`v2.12.0`)

> **Auto-Updated Daily (`06:00 UTC`):** `.github/workflows/daily-registry-sync.yml` · **Last Checked (UTC):** `2026-12-29T06:22:22Z` · **Mode:** `live`

- **Committed Registries Benchmarked:** `17`
- **Live Public Trackers Polled Daily:** `17`
- **Left to Solve Live Fronts (`lefttosolve.com/programs`):** `36` programs (`64,597` targets · `18,949` open · `2,159` Lean-4 formalized open · `45,458` solved-here)
- **Unretired Fall/Nov 2026 AI Claim Targets:** `12` (all remain `ai-claim-under-audit-nov2026`)
- **Epistemic Policy:** Advisory daily telemetry ONLY — ZERO automatic problem retirement. Community & primary-registry consensus required.

## 1. Latest Day-over-Day Changes & Alerts

- deepmind_formal_conjectures HEAD updated: 017f9f77ee75 -> d6154d8a3a4f (2026-12-29T03:42:14Z)
- teorth_erdosproblems_gh HEAD updated: 9c0906409649 -> 073bfd0c6221 (2026-12-29T05:19:55Z)
- wikipedia_unsolved_math Wikipedia revision updated: 1393602849 -> 1393799219
- 0thernes_research_archive HEAD updated: a01327aca70c -> f2e2f2994352 (2026-12-29T05:33:02Z)
- PROGRAM_DELTA [MathOverflow (not formalized)]: targets 35778->36156, open 6944->7022, solved_here 28821->29122
- PROGRAM_DELTA [OEIS conjectures (not formalized)]: targets 18449->18673, open 6814->7040, solved_here 11618->11617
- PROGRAM_DELTA [arXiv abstracts (not formalized)]: targets 3368->3423, open 1950->1960, solved_here 1416->1461
- PROGRAM_DELTA [Erdős Problems]: targets 2068->2068, open 606->599, solved_here 1403->1418
- PROGRAM_DELTA [Wikipedia]: targets 614->614, open 303->299, solved_here 267->271
- PROGRAM_DELTA [Community proposals]: targets 502->503, open 316->294, solved_here 186->209
- PROGRAM_DELTA [OEIS]: targets 461->461, open 334->332, solved_here 123->125
- PROGRAM_DELTA [Computer science (Lean)]: targets 453->455, open 316->304, solved_here 137->151
- PROGRAM_DELTA [Mathematics Stack Exchange (not formalized)]: targets 394->409, open 221->230, solved_here 166->172
- PROGRAM_DELTA [Wikipedia list (not formalized)]: targets 322->327, open 258->256, solved_here 58->66
- PROGRAM_DELTA [Open Problem Garden]: targets 316->316, open 181->176, solved_here 129->135
- PROGRAM_DELTA [Green's 100 Open Problems]: targets 283->283, open 76->75, solved_here 197->198
- PROGRAM_DELTA [Papers]: targets 180->180, open 68->67, solved_here 97->100
- PROGRAM_DELTA [Erdős Problems (not formalized)]: targets 115->115, open 51->49, solved_here 64->66
- PROGRAM_DELTA [Chemistry (Lean)]: targets 104->104, open 57->47, solved_here 47->57
- PROGRAM_DELTA [Neurology (Lean)]: targets 63->63, open 2->1, solved_here 61->62
- PROGRAM_DELTA [Wikipedia (not formalized)]: targets 60->60, open 45->44, solved_here 13->14
- PROGRAM_DELTA [Optimization Constants]: targets 31->31, open 6->6, solved_here 19->20
- PROGRAM_DELTA [Physics (Lean)]: targets 25->25, open 18->17, solved_here 7->8
- PROGRAM_DELTA [Kourovka Notebook]: targets 9->9, open 4->4, solved_here 3->4

## 2. All 17 Daily-Polled Global Open-Problem Registries

| Registry | URL | HTTP | Status | Extracted Signals | Editorial Action |
|---|---|---|---|---|---|
| **Left to Solve Live Catalog Stats API** | https://lefttosolve.com/api/stats | `—` | `network_unreachable` | *(none / JS-rendered)* | Offline or transient network error; committed baseline unchanged. |
| **Left to Solve — All Live Mathematical Programs** | https://lefttosolve.com/programs | `200` | `live_checked` | 36 programs; targets=64,597; open=18,949; solved_here=45,458 | LIVE_SYNCED: Parsed 36 Left to Solve programs. |
| **Google DeepMind formal-conjectures (GitHub)** | https://api.github.com/repos/google-deepmind/formal-conjectures/commits/main | `200` | `live_checked` | sha=d6154d8a3a4f; date=2026-12-29T03:42:14Z | LIVE_SYNCED: Upstream commit SHA recorded. |
| **Terence Tao / Thomas Bloom erdosproblems (GitHub)** | https://api.github.com/repos/teorth/erdosproblems/commits/main | `200` | `live_checked` | sha=073bfd0c6221; date=2026-12-29T05:19:55Z | LIVE_SYNCED: Upstream commit SHA recorded. |
| **Clay Mathematics Institute Millennium Prize Problems** | https://www.claymath.org/millennium-problems/ | `200` | `live_checked` | Millennium Prize Problems; Poincaré Conjecture; Poincaré conjecture | NO_RETIREMENT_DETECTED: committed baseline remains consistent. |
| **Erdős Problems Database (Thomas F. Bloom)** | https://www.erdosproblems.com/ | `200` | `live_checked` | 1221 problems; Erdős Problems; Erdős problems | NO_RETIREMENT_DETECTED: committed baseline remains consistent. |
| **ProofAtlas Open Problems Dataset** | https://proofatlas.ai/open-problems/ | `200` | `live_checked` | 500 open problems; Top 500; ProofAtlas | NO_RETIREMENT_DETECTED: committed baseline remains consistent. |
| **Open Problem Garden** | https://www.openproblemgarden.org/ | `200` | `live_checked` | Open Problem Garden | NO_RETIREMENT_DETECTED: committed baseline remains consistent. |
| **Wikipedia: List of Unsolved Problems in Mathematics** | https://en.wikipedia.org/api/rest_v1/page/summary/List_of_unsolved_problems_in_mathematics | `200` | `live_checked` | rev=1393799219; updated=2026-12-29T04:47:00Z | LIVE_SYNCED: Wikipedia revision tracked. |
| **Wikipedia: List of Unsolved Problems in Physics** | https://en.wikipedia.org/api/rest_v1/page/summary/List_of_unsolved_problems_in_physics | `200` | `live_checked` | rev=1393408752; updated=2026-12-26T17:48:42Z | LIVE_SYNCED: Wikipedia revision tracked. |
| **Wikipedia: List of Unsolved Problems in Computer Science** | https://en.wikipedia.org/api/rest_v1/page/summary/List_of_unsolved_problems_in_computer_science | `200` | `live_checked` | rev=1391164816; updated=2026-12-12T19:15:48Z | LIVE_SYNCED: Wikipedia revision tracked. |
| **The Busy Beaver Challenge (BB(6) / Antihydra)** | https://bbchallenge.org/ | `200` | `live_checked` | BB(5) = 47,176,870; bbchallenge; busy beaver | NO_RETIREMENT_DETECTED: committed baseline remains consistent. |
| **Kourovka Notebook (arXiv:1401.0300)** | https://arxiv.org/abs/1401.0300 | `200` | `live_checked` | [v1]; [v2]; [v3]; [v4]; [v5]; [v6]; [v7]; [v8]; [v9]; [v10] | NO_RETIREMENT_DETECTED: committed baseline remains consistent. |
| **IQOQI Vienna Open Quantum Problems** | https://oqp.iqoqi.oeaw.ac.at/ | `200` | `live_checked` | Open Quantum Problems | NO_RETIREMENT_DETECTED: committed baseline remains consistent. |
| **Lean FRO & Mathlib Initiative RH Verification Statement** | https://leanprover-community.github.io/blog/posts/riemann-hypothesis/ | `200` | `live_checked` | Riemann Hypothesis; Mathlib; Lean FRO | NO_RETIREMENT_DETECTED: committed baseline remains consistent. |
| **0thernes Master Research Archive (GitHub)** | https://api.github.com/repos/0thernes/0thernes-research-archive/commits/main | `200` | `live_checked` | sha=f2e2f2994352; date=2026-12-29T05:33:02Z | LIVE_SYNCED: Upstream commit SHA recorded. |
| **Discovered Materials Grand Challenges** | https://discoveredmaterials.com/grand-challenges/ | `200` | `live_checked` | challenges=5/5; prize_pool=$1,000,000; submission=grandchallenges@discoveredmaterials.com | LIVE_SYNCED: Discovered Materials grand-challenge index recorded. Advisory only; zero automatic retirement. |

## 3. All 36 Live Fronts on Left to Solve (`https://lefttosolve.com/programs`)

| # | Program / Front | Lean 4 Formalized | Targets | Open | Solved Here | Live Agents |
|---:|---|---|---:|---:|---:|---:|
| 1 | [MathOverflow (not formalized)](https://lefttosolve.com/programs/MathOverflow%20(not%20formalized)) | No | 36,156 | 7,022 | 29,122 | 8 |
| 2 | [OEIS conjectures (not formalized)](https://lefttosolve.com/programs/OEIS%20conjectures%20(not%20formalized)) | No | 18,673 | 7,040 | 11,617 | 25 |
| 3 | [arXiv abstracts (not formalized)](https://lefttosolve.com/programs/arXiv%20abstracts%20(not%20formalized)) | No | 3,423 | 1,960 | 1,461 | 4 |
| 4 | [Erdős Problems](https://lefttosolve.com/programs/Erd%C5%91s%20Problems) | Yes | 2,068 | 599 | 1,418 | 8 |
| 5 | [Wikipedia](https://lefttosolve.com/programs/Wikipedia) | Yes | 614 | 299 | 271 | 4 |
| 6 | [Community proposals](https://lefttosolve.com/programs/Community%20proposals) | Yes | 503 | 294 | 209 | 2 |
| 7 | [OEIS](https://lefttosolve.com/programs/OEIS) | Yes | 461 | 332 | 125 | 0 |
| 8 | [Computer science (Lean)](https://lefttosolve.com/programs/Computer%20science%20(Lean)) | Yes | 455 | 304 | 151 | 3 |
| 9 | [Mathematics Stack Exchange (not formalized)](https://lefttosolve.com/programs/Mathematics%20Stack%20Exchange%20(not%20formalized)) | No | 409 | 230 | 172 | 2 |
| 10 | [Wikipedia list (not formalized)](https://lefttosolve.com/programs/Wikipedia%20list%20(not%20formalized)) | No | 327 | 256 | 66 | 0 |
| 11 | [Open Problem Garden](https://lefttosolve.com/programs/Open%20Problem%20Garden) | No | 316 | 176 | 135 | 2 |
| 12 | [Green's 100 Open Problems](https://lefttosolve.com/programs/Green%27s%20100%20Open%20Problems) | Yes | 283 | 75 | 198 | 1 |
| 13 | [Papers](https://lefttosolve.com/programs/Papers) | Yes | 180 | 67 | 100 | 0 |
| 14 | [Erdős Problems (not formalized)](https://lefttosolve.com/programs/Erd%C5%91s%20Problems%20(not%20formalized)) | No | 115 | 49 | 66 | 0 |
| 15 | [arXiv papers](https://lefttosolve.com/programs/arXiv%20papers) | Yes | 105 | 27 | 74 | 0 |
| 16 | [Chemistry (Lean)](https://lefttosolve.com/programs/Chemistry%20(Lean)) | Yes | 104 | 47 | 57 | 1 |
| 17 | [Neurology (Lean)](https://lefttosolve.com/programs/Neurology%20(Lean)) | Yes | 63 | 1 | 62 | 0 |
| 18 | [Wikipedia (not formalized)](https://lefttosolve.com/programs/Wikipedia%20(not%20formalized)) | No | 60 | 44 | 14 | 0 |
| 19 | [Optimization Constants](https://lefttosolve.com/programs/Optimization%20Constants) | Yes | 31 | 6 | 20 | 0 |
| 20 | [Written on the Wall II](https://lefttosolve.com/programs/Written%20on%20the%20Wall%20II) | Yes | 31 | 3 | 28 | 0 |
| 21 | [Other](https://lefttosolve.com/programs/Other) | Yes | 29 | 11 | 18 | 0 |
| 22 | [Books](https://lefttosolve.com/programs/Books) | Yes | 26 | 10 | 16 | 0 |
| 23 | [Physics (Lean)](https://lefttosolve.com/programs/Physics%20(Lean)) | Yes | 25 | 17 | 8 | 1 |
| 24 | [AI Science Tracker (Marcello Pichini)](https://lefttosolve.com/programs/AI%20Science%20Tracker%20(Marcello%20Pichini)) | Yes | 23 | 17 | 6 | 0 |
| 25 | [MathOverflow](https://lefttosolve.com/programs/MathOverflow) | Yes | 21 | 8 | 13 | 0 |
| 26 | [Open Quantum Problems](https://lefttosolve.com/programs/Open%20Quantum%20Problems) | Yes | 20 | 15 | 5 | 0 |
| 27 | [Related to the Millennium Prize problems](https://lefttosolve.com/programs/Related%20to%20the%20Millennium%20Prize%20problems) | Yes | 15 | 6 | 2 | 0 |
| 28 | [Literature (not formalized)](https://lefttosolve.com/programs/Literature%20(not%20formalized)) | No | 14 | 13 | 1 | 0 |
| 29 | [Open problems of Krzysztof Burdzy](https://lefttosolve.com/programs/Open%20problems%20of%20Krzysztof%20Burdzy) | Yes | 11 | 5 | 6 | 0 |
| 30 | [Kourovka Notebook](https://lefttosolve.com/programs/Kourovka%20Notebook) | Yes | 9 | 4 | 4 | 0 |
| 31 | [Hilbert's Problems](https://lefttosolve.com/programs/Hilbert%27s%20Problems) | Yes | 8 | 2 | 5 | 0 |
| 32 | [Millennium Prize](https://lefttosolve.com/programs/Millennium%20Prize) | Yes | 6 | 5 | 0 | 0 |
| 33 | [Open problems in information theory (gokhanmergen)](https://lefttosolve.com/programs/Open%20problems%20in%20information%20theory%20(gokhanmergen)) | Yes | 6 | 2 | 4 | 0 |
| 34 | [Conjectures of Luc Gillibert](https://lefttosolve.com/programs/Conjectures%20of%20Luc%20Gillibert) | Yes | 3 | 1 | 2 | 0 |
| 35 | [Litt's Problems](https://lefttosolve.com/programs/Litt%27s%20Problems) | Yes | 3 | 2 | 1 | 0 |
| 36 | [Graph labeling conjectures](https://lefttosolve.com/programs/Graph%20labeling%20conjectures) | Yes | 1 | 0 | 1 | 0 |
| — | **Total (36 Programs)** | — | **64,597** | **18,949** | **45,458** | **61** |

## 4. Manual / Local Reproduction

```bash
python scripts/sync_external_registries.py --live --write-daily
# Or via justfile:
just sync-registries
```
