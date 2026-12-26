# Daily External Open-Problem Registry & Left-to-Solve Tracker (`v2.12.0`)

> **Auto-Updated Daily (`06:00 UTC`):** `.github/workflows/daily-registry-sync.yml` · **Last Checked (UTC):** `2026-12-26T06:19:16Z` · **Mode:** `live`

- **Committed Registries Benchmarked:** `17`
- **Live Public Trackers Polled Daily:** `17`
- **Left to Solve Live Fronts (`lefttosolve.com/programs`):** `35` programs (`63,847` targets · `24,700` open · `2,412` Lean-4 formalized open · `38,788` solved-here)
- **Unretired Fall/Nov 2026 AI Claim Targets:** `12` (all remain `ai-claim-under-audit-nov2026`)
- **Epistemic Policy:** Advisory daily telemetry ONLY — ZERO automatic problem retirement. Community & primary-registry consensus required.

## 1. Latest Day-over-Day Changes & Alerts

- deepmind_formal_conjectures HEAD updated: 2413e93dbd55 -> 685248b9d6c7 (2026-12-25T20:28:05Z)
- teorth_erdosproblems_gh HEAD updated: 0906453db2e2 -> 73d784cdcf64 (2026-12-26T04:30:29Z)
- wikipedia_unsolved_math Wikipedia revision updated: 1393114038 -> 1393309493
- 0thernes_research_archive HEAD updated: d10d2d2d36b5 -> 894b540a1564 (2026-12-26T05:25:09Z)
- PROGRAM_DELTA [MathOverflow (not formalized)]: targets 35771->35777, open 12484->12463, solved_here 23150->23169
- PROGRAM_DELTA [OEIS conjectures (not formalized)]: targets 18446->18449, open 6861->6850, solved_here 11566->11581
- PROGRAM_DELTA [arXiv abstracts (not formalized)]: targets 3367->3368, open 2203->2164, solved_here 1158->1197
- PROGRAM_DELTA [Erdős Problems]: targets 2068->2068, open 654->653, solved_here 1349->1353
- PROGRAM_DELTA [Wikipedia]: targets 614->614, open 310->309, solved_here 257->258
- PROGRAM_DELTA [Community proposals]: targets 488->496, open 377->356, solved_here 111->140
- PROGRAM_DELTA [Computer science (Lean)]: targets 453->453, open 428->371, solved_here 25->82
- PROGRAM_DELTA [Mathematics Stack Exchange (not formalized)]: targets 394->394, open 236->234, solved_here 151->153
- PROGRAM_DELTA [Wikipedia list (not formalized)]: targets 322->322, open 271->270, solved_here 45->46
- PROGRAM_DELTA [Open Problem Garden]: targets 316->316, open 191->189, solved_here 116->118
- PROGRAM_DELTA [Papers]: targets 180->180, open 69->69, solved_here 92->94
- PROGRAM_DELTA [Erdős Problems (not formalized)]: targets 115->115, open 58->57, solved_here 57->58
- PROGRAM_DELTA [Chemistry (Lean)]: targets 104->104, open 76->72, solved_here 28->32
- PROGRAM_DELTA [Optimization Constants]: targets 31->31, open 6->6, solved_here 18->19
- PROGRAM_DELTA [Physics (Lean)]: targets 25->25, open 24->21, solved_here 1->4

## 2. All 17 Daily-Polled Global Open-Problem Registries

| Registry | URL | HTTP | Status | Extracted Signals | Editorial Action |
|---|---|---|---|---|---|
| **Left to Solve Live Catalog Stats API** | https://lefttosolve.com/api/stats | `—` | `network_unreachable` | *(none / JS-rendered)* | Offline or transient network error; committed baseline unchanged. |
| **Left to Solve — All Live Mathematical Programs** | https://lefttosolve.com/programs | `200` | `live_checked` | 35 programs; targets=63,847; open=24,700; solved_here=38,788 | LIVE_SYNCED: Parsed 35 Left to Solve programs. |
| **Google DeepMind formal-conjectures (GitHub)** | https://api.github.com/repos/google-deepmind/formal-conjectures/commits/main | `200` | `live_checked` | sha=685248b9d6c7; date=2026-12-25T20:28:05Z | LIVE_SYNCED: Upstream commit SHA recorded. |
| **Terence Tao / Thomas Bloom erdosproblems (GitHub)** | https://api.github.com/repos/teorth/erdosproblems/commits/main | `200` | `live_checked` | sha=73d784cdcf64; date=2026-12-26T04:30:29Z | LIVE_SYNCED: Upstream commit SHA recorded. |
| **Clay Mathematics Institute Millennium Prize Problems** | https://www.claymath.org/millennium-problems/ | `200` | `live_checked` | Millennium Prize Problems; Poincaré Conjecture; Poincaré conjecture | NO_RETIREMENT_DETECTED: committed baseline remains consistent. |
| **Erdős Problems Database (Thomas F. Bloom)** | https://www.erdosproblems.com/ | `200` | `live_checked` | 1221 problems; Erdős Problems; Erdős problems | NO_RETIREMENT_DETECTED: committed baseline remains consistent. |
| **ProofAtlas Open Problems Dataset** | https://proofatlas.ai/open-problems/ | `200` | `live_checked` | 500 open problems; Top 500; ProofAtlas | NO_RETIREMENT_DETECTED: committed baseline remains consistent. |
| **Open Problem Garden** | https://www.openproblemgarden.org/ | `200` | `live_checked` | Open Problem Garden | NO_RETIREMENT_DETECTED: committed baseline remains consistent. |
| **Wikipedia: List of Unsolved Problems in Mathematics** | https://en.wikipedia.org/api/rest_v1/page/summary/List_of_unsolved_problems_in_mathematics | `200` | `live_checked` | rev=1393309493; updated=2026-12-25T22:13:41Z | LIVE_SYNCED: Wikipedia revision tracked. |
| **Wikipedia: List of Unsolved Problems in Physics** | https://en.wikipedia.org/api/rest_v1/page/summary/List_of_unsolved_problems_in_physics | `200` | `live_checked` | rev=1391041949; updated=2026-12-12T01:23:52Z | LIVE_SYNCED: Wikipedia revision tracked. |
| **Wikipedia: List of Unsolved Problems in Computer Science** | https://en.wikipedia.org/api/rest_v1/page/summary/List_of_unsolved_problems_in_computer_science | `200` | `live_checked` | rev=1391164816; updated=2026-12-12T19:15:48Z | LIVE_SYNCED: Wikipedia revision tracked. |
| **The Busy Beaver Challenge (BB(6) / Antihydra)** | https://bbchallenge.org/ | `200` | `live_checked` | BB(5) = 47,176,870; bbchallenge; busy beaver | NO_RETIREMENT_DETECTED: committed baseline remains consistent. |
| **Kourovka Notebook (arXiv:1401.0300)** | https://arxiv.org/abs/1401.0300 | `200` | `live_checked` | [v1]; [v2]; [v3]; [v4]; [v5]; [v6]; [v7]; [v8]; [v9]; [v10] | NO_RETIREMENT_DETECTED: committed baseline remains consistent. |
| **IQOQI Vienna Open Quantum Problems** | https://oqp.iqoqi.oeaw.ac.at/ | `200` | `live_checked` | Open Quantum Problems | NO_RETIREMENT_DETECTED: committed baseline remains consistent. |
| **Lean FRO & Mathlib Initiative RH Verification Statement** | https://leanprover-community.github.io/blog/posts/riemann-hypothesis/ | `200` | `live_checked` | Riemann Hypothesis; Mathlib; Lean FRO | NO_RETIREMENT_DETECTED: committed baseline remains consistent. |
| **0thernes Master Research Archive (GitHub)** | https://api.github.com/repos/0thernes/0thernes-research-archive/commits/main | `200` | `live_checked` | sha=894b540a1564; date=2026-12-26T05:25:09Z | LIVE_SYNCED: Upstream commit SHA recorded. |
| **Discovered Materials Grand Challenges** | https://discoveredmaterials.com/grand-challenges/ | `200` | `live_checked` | challenges=5/5; prize_pool=$1,000,000; submission=grandchallenges@discoveredmaterials.com | LIVE_SYNCED: Discovered Materials grand-challenge index recorded. Advisory only; zero automatic retirement. |

## 3. All 35 Live Fronts on Left to Solve (`https://lefttosolve.com/programs`)

| # | Program / Front | Lean 4 Formalized | Targets | Open | Solved Here | Live Agents |
|---:|---|---|---:|---:|---:|---:|
| 1 | [MathOverflow (not formalized)](https://lefttosolve.com/programs/MathOverflow%20(not%20formalized)) | No | 35,777 | 12,463 | 23,169 | 11 |
| 2 | [OEIS conjectures (not formalized)](https://lefttosolve.com/programs/OEIS%20conjectures%20(not%20formalized)) | No | 18,449 | 6,850 | 11,581 | 18 |
| 3 | [arXiv abstracts (not formalized)](https://lefttosolve.com/programs/arXiv%20abstracts%20(not%20formalized)) | No | 3,368 | 2,164 | 1,197 | 1 |
| 4 | [Erdős Problems](https://lefttosolve.com/programs/Erd%C5%91s%20Problems) | Yes | 2,068 | 653 | 1,353 | 9 |
| 5 | [Wikipedia](https://lefttosolve.com/programs/Wikipedia) | Yes | 614 | 309 | 258 | 1 |
| 6 | [Community proposals](https://lefttosolve.com/programs/Community%20proposals) | Yes | 496 | 356 | 140 | 4 |
| 7 | [OEIS](https://lefttosolve.com/programs/OEIS) | Yes | 461 | 337 | 119 | 0 |
| 8 | [Computer science (Lean)](https://lefttosolve.com/programs/Computer%20science%20(Lean)) | Yes | 453 | 371 | 82 | 3 |
| 9 | [Mathematics Stack Exchange (not formalized)](https://lefttosolve.com/programs/Mathematics%20Stack%20Exchange%20(not%20formalized)) | No | 394 | 234 | 153 | 0 |
| 10 | [Wikipedia list (not formalized)](https://lefttosolve.com/programs/Wikipedia%20list%20(not%20formalized)) | No | 322 | 270 | 46 | 1 |
| 11 | [Open Problem Garden](https://lefttosolve.com/programs/Open%20Problem%20Garden) | No | 316 | 189 | 118 | 0 |
| 12 | [Green's 100 Open Problems](https://lefttosolve.com/programs/Green%27s%20100%20Open%20Problems) | Yes | 283 | 94 | 177 | 0 |
| 13 | [Papers](https://lefttosolve.com/programs/Papers) | Yes | 180 | 69 | 94 | 0 |
| 14 | [Erdős Problems (not formalized)](https://lefttosolve.com/programs/Erd%C5%91s%20Problems%20(not%20formalized)) | No | 115 | 57 | 58 | 0 |
| 15 | [arXiv papers](https://lefttosolve.com/programs/arXiv%20papers) | Yes | 105 | 28 | 73 | 3 |
| 16 | [Chemistry (Lean)](https://lefttosolve.com/programs/Chemistry%20(Lean)) | Yes | 104 | 72 | 32 | 2 |
| 17 | [Wikipedia (not formalized)](https://lefttosolve.com/programs/Wikipedia%20(not%20formalized)) | No | 60 | 47 | 11 | 0 |
| 18 | [Optimization Constants](https://lefttosolve.com/programs/Optimization%20Constants) | Yes | 31 | 6 | 19 | 0 |
| 19 | [Written on the Wall II](https://lefttosolve.com/programs/Written%20on%20the%20Wall%20II) | Yes | 31 | 3 | 28 | 0 |
| 20 | [Other](https://lefttosolve.com/programs/Other) | Yes | 29 | 12 | 17 | 0 |
| 21 | [Books](https://lefttosolve.com/programs/Books) | Yes | 26 | 11 | 14 | 0 |
| 22 | [Physics (Lean)](https://lefttosolve.com/programs/Physics%20(Lean)) | Yes | 25 | 21 | 4 | 2 |
| 23 | [AI Science Tracker (Marcello Pichini)](https://lefttosolve.com/programs/AI%20Science%20Tracker%20(Marcello%20Pichini)) | Yes | 23 | 17 | 6 | 0 |
| 24 | [MathOverflow](https://lefttosolve.com/programs/MathOverflow) | Yes | 21 | 8 | 13 | 0 |
| 25 | [Open Quantum Problems](https://lefttosolve.com/programs/Open%20Quantum%20Problems) | Yes | 20 | 16 | 4 | 0 |
| 26 | [Related to the Millennium Prize problems](https://lefttosolve.com/programs/Related%20to%20the%20Millennium%20Prize%20problems) | Yes | 15 | 7 | 2 | 0 |
| 27 | [Literature (not formalized)](https://lefttosolve.com/programs/Literature%20(not%20formalized)) | No | 14 | 14 | 0 | 0 |
| 28 | [Open problems of Krzysztof Burdzy](https://lefttosolve.com/programs/Open%20problems%20of%20Krzysztof%20Burdzy) | Yes | 11 | 5 | 6 | 0 |
| 29 | [Kourovka Notebook](https://lefttosolve.com/programs/Kourovka%20Notebook) | Yes | 9 | 4 | 3 | 0 |
| 30 | [Hilbert's Problems](https://lefttosolve.com/programs/Hilbert%27s%20Problems) | Yes | 8 | 2 | 4 | 0 |
| 31 | [Millennium Prize](https://lefttosolve.com/programs/Millennium%20Prize) | Yes | 6 | 5 | 0 | 0 |
| 32 | [Open problems in information theory (gokhanmergen)](https://lefttosolve.com/programs/Open%20problems%20in%20information%20theory%20(gokhanmergen)) | Yes | 6 | 3 | 3 | 0 |
| 33 | [Conjectures of Luc Gillibert](https://lefttosolve.com/programs/Conjectures%20of%20Luc%20Gillibert) | Yes | 3 | 1 | 2 | 0 |
| 34 | [Litt's Problems](https://lefttosolve.com/programs/Litt%27s%20Problems) | Yes | 3 | 2 | 1 | 0 |
| 35 | [Graph labeling conjectures](https://lefttosolve.com/programs/Graph%20labeling%20conjectures) | Yes | 1 | 0 | 1 | 0 |
| — | **Total (35 Programs)** | — | **63,847** | **24,700** | **38,788** | **55** |

## 4. Manual / Local Reproduction

```bash
python scripts/sync_external_registries.py --live --write-daily
# Or via justfile:
just sync-registries
```
