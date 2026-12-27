# Daily External Open-Problem Registry & Left-to-Solve Tracker (`v2.12.0`)

> **Auto-Updated Daily (`06:00 UTC`):** `.github/workflows/daily-registry-sync.yml` · **Last Checked (UTC):** `2026-12-27T06:20:55Z` · **Mode:** `live`

- **Committed Registries Benchmarked:** `17`
- **Live Public Trackers Polled Daily:** `17`
- **Left to Solve Live Fronts (`lefttosolve.com/programs`):** `35` programs (`63,853` targets · `24,550` open · `2,318` Lean-4 formalized open · `38,948` solved-here)
- **Unretired Fall/Nov 2026 AI Claim Targets:** `12` (all remain `ai-claim-under-audit-nov2026`)
- **Epistemic Policy:** Advisory daily telemetry ONLY — ZERO automatic problem retirement. Community & primary-registry consensus required.

## 1. Latest Day-over-Day Changes & Alerts

- deepmind_formal_conjectures HEAD updated: 685248b9d6c7 -> d3dbc6f0a6e8 (2026-12-26T14:34:47Z)
- teorth_erdosproblems_gh HEAD updated: 73d784cdcf64 -> 350b210f569a (2026-12-26T17:36:47Z)
- wikipedia_unsolved_math Wikipedia revision updated: 1393309493 -> 1393424488
- wikipedia_unsolved_physics Wikipedia revision updated: 1391041949 -> 1393408752
- 0thernes_research_archive HEAD updated: 894b540a1564 -> f6e375980d42 (2026-12-27T00:43:28Z)
- PROGRAM_DELTA [MathOverflow (not formalized)]: targets 35777->35777, open 12463->12520, solved_here 23169->23106
- PROGRAM_DELTA [OEIS conjectures (not formalized)]: targets 18449->18449, open 6850->6827, solved_here 11581->11603
- PROGRAM_DELTA [arXiv abstracts (not formalized)]: targets 3368->3368, open 2164->2093, solved_here 1197->1269
- PROGRAM_DELTA [Erdős Problems]: targets 2068->2068, open 653->620, solved_here 1353->1389
- PROGRAM_DELTA [Wikipedia]: targets 614->614, open 309->305, solved_here 258->264
- PROGRAM_DELTA [Community proposals]: targets 496->502, open 356->337, solved_here 140->165
- PROGRAM_DELTA [OEIS]: targets 461->461, open 337->334, solved_here 119->122
- PROGRAM_DELTA [Computer science (Lean)]: targets 453->453, open 371->364, solved_here 82->89
- PROGRAM_DELTA [Mathematics Stack Exchange (not formalized)]: targets 394->394, open 234->230, solved_here 153->157
- PROGRAM_DELTA [Wikipedia list (not formalized)]: targets 322->322, open 270->266, solved_here 46->50
- PROGRAM_DELTA [Open Problem Garden]: targets 316->316, open 189->187, solved_here 118->122
- PROGRAM_DELTA [Green's 100 Open Problems]: targets 283->283, open 94->80, solved_here 177->193
- PROGRAM_DELTA [Papers]: targets 180->180, open 69->68, solved_here 94->96
- PROGRAM_DELTA [Erdős Problems (not formalized)]: targets 115->115, open 57->51, solved_here 58->64
- PROGRAM_DELTA [arXiv papers]: targets 105->105, open 28->27, solved_here 73->74
- PROGRAM_DELTA [Chemistry (Lean)]: targets 104->104, open 72->66, solved_here 32->38
- PROGRAM_DELTA [Wikipedia (not formalized)]: targets 60->60, open 47->45, solved_here 11->13
- PROGRAM_DELTA [Other]: targets 29->29, open 12->11, solved_here 17->18
- PROGRAM_DELTA [Physics (Lean)]: targets 25->25, open 21->18, solved_here 4->7
- PROGRAM_DELTA [Related to the Millennium Prize problems]: targets 15->15, open 7->6, solved_here 2->2
- PROGRAM_DELTA [Literature (not formalized)]: targets 14->14, open 14->13, solved_here 0->1
- PROGRAM_DELTA [Hilbert's Problems]: targets 8->8, open 2->2, solved_here 4->5
- PROGRAM_DELTA [Open problems in information theory (gokhanmergen)]: targets 6->6, open 3->2, solved_here 3->4

## 2. All 17 Daily-Polled Global Open-Problem Registries

| Registry | URL | HTTP | Status | Extracted Signals | Editorial Action |
|---|---|---|---|---|---|
| **Left to Solve Live Catalog Stats API** | https://lefttosolve.com/api/stats | `—` | `network_unreachable` | *(none / JS-rendered)* | Offline or transient network error; committed baseline unchanged. |
| **Left to Solve — All Live Mathematical Programs** | https://lefttosolve.com/programs | `200` | `live_checked` | 35 programs; targets=63,853; open=24,550; solved_here=38,948 | LIVE_SYNCED: Parsed 35 Left to Solve programs. |
| **Google DeepMind formal-conjectures (GitHub)** | https://api.github.com/repos/google-deepmind/formal-conjectures/commits/main | `200` | `live_checked` | sha=d3dbc6f0a6e8; date=2026-12-26T14:34:47Z | LIVE_SYNCED: Upstream commit SHA recorded. |
| **Terence Tao / Thomas Bloom erdosproblems (GitHub)** | https://api.github.com/repos/teorth/erdosproblems/commits/main | `200` | `live_checked` | sha=350b210f569a; date=2026-12-26T17:36:47Z | LIVE_SYNCED: Upstream commit SHA recorded. |
| **Clay Mathematics Institute Millennium Prize Problems** | https://www.claymath.org/millennium-problems/ | `200` | `live_checked` | Millennium Prize Problems; Poincaré Conjecture; Poincaré conjecture | NO_RETIREMENT_DETECTED: committed baseline remains consistent. |
| **Erdős Problems Database (Thomas F. Bloom)** | https://www.erdosproblems.com/ | `200` | `live_checked` | 1221 problems; Erdős Problems; Erdős problems | NO_RETIREMENT_DETECTED: committed baseline remains consistent. |
| **ProofAtlas Open Problems Dataset** | https://proofatlas.ai/open-problems/ | `200` | `live_checked` | 500 open problems; Top 500; ProofAtlas | NO_RETIREMENT_DETECTED: committed baseline remains consistent. |
| **Open Problem Garden** | https://www.openproblemgarden.org/ | `200` | `live_checked` | Open Problem Garden | NO_RETIREMENT_DETECTED: committed baseline remains consistent. |
| **Wikipedia: List of Unsolved Problems in Mathematics** | https://en.wikipedia.org/api/rest_v1/page/summary/List_of_unsolved_problems_in_mathematics | `200` | `live_checked` | rev=1393424488; updated=2026-12-26T20:07:11Z | LIVE_SYNCED: Wikipedia revision tracked. |
| **Wikipedia: List of Unsolved Problems in Physics** | https://en.wikipedia.org/api/rest_v1/page/summary/List_of_unsolved_problems_in_physics | `200` | `live_checked` | rev=1393408752; updated=2026-12-26T17:48:42Z | LIVE_SYNCED: Wikipedia revision tracked. |
| **Wikipedia: List of Unsolved Problems in Computer Science** | https://en.wikipedia.org/api/rest_v1/page/summary/List_of_unsolved_problems_in_computer_science | `200` | `live_checked` | rev=1391164816; updated=2026-12-12T19:15:48Z | LIVE_SYNCED: Wikipedia revision tracked. |
| **The Busy Beaver Challenge (BB(6) / Antihydra)** | https://bbchallenge.org/ | `200` | `live_checked` | BB(5) = 47,176,870; bbchallenge; busy beaver | NO_RETIREMENT_DETECTED: committed baseline remains consistent. |
| **Kourovka Notebook (arXiv:1401.0300)** | https://arxiv.org/abs/1401.0300 | `200` | `live_checked` | [v1]; [v2]; [v3]; [v4]; [v5]; [v6]; [v7]; [v8]; [v9]; [v10] | NO_RETIREMENT_DETECTED: committed baseline remains consistent. |
| **IQOQI Vienna Open Quantum Problems** | https://oqp.iqoqi.oeaw.ac.at/ | `200` | `live_checked` | Open Quantum Problems | NO_RETIREMENT_DETECTED: committed baseline remains consistent. |
| **Lean FRO & Mathlib Initiative RH Verification Statement** | https://leanprover-community.github.io/blog/posts/riemann-hypothesis/ | `200` | `live_checked` | Riemann Hypothesis; Mathlib; Lean FRO | NO_RETIREMENT_DETECTED: committed baseline remains consistent. |
| **0thernes Master Research Archive (GitHub)** | https://api.github.com/repos/0thernes/0thernes-research-archive/commits/main | `200` | `live_checked` | sha=f6e375980d42; date=2026-12-27T00:43:28Z | LIVE_SYNCED: Upstream commit SHA recorded. |
| **Discovered Materials Grand Challenges** | https://discoveredmaterials.com/grand-challenges/ | `200` | `live_checked` | challenges=5/5; prize_pool=$1,000,000; submission=grandchallenges@discoveredmaterials.com | LIVE_SYNCED: Discovered Materials grand-challenge index recorded. Advisory only; zero automatic retirement. |

## 3. All 35 Live Fronts on Left to Solve (`https://lefttosolve.com/programs`)

| # | Program / Front | Lean 4 Formalized | Targets | Open | Solved Here | Live Agents |
|---:|---|---|---:|---:|---:|---:|
| 1 | [MathOverflow (not formalized)](https://lefttosolve.com/programs/MathOverflow%20(not%20formalized)) | No | 35,777 | 12,520 | 23,106 | 18 |
| 2 | [OEIS conjectures (not formalized)](https://lefttosolve.com/programs/OEIS%20conjectures%20(not%20formalized)) | No | 18,449 | 6,827 | 11,603 | 14 |
| 3 | [arXiv abstracts (not formalized)](https://lefttosolve.com/programs/arXiv%20abstracts%20(not%20formalized)) | No | 3,368 | 2,093 | 1,269 | 5 |
| 4 | [Erdős Problems](https://lefttosolve.com/programs/Erd%C5%91s%20Problems) | Yes | 2,068 | 620 | 1,389 | 9 |
| 5 | [Wikipedia](https://lefttosolve.com/programs/Wikipedia) | Yes | 614 | 305 | 264 | 4 |
| 6 | [Community proposals](https://lefttosolve.com/programs/Community%20proposals) | Yes | 502 | 337 | 165 | 8 |
| 7 | [OEIS](https://lefttosolve.com/programs/OEIS) | Yes | 461 | 334 | 122 | 0 |
| 8 | [Computer science (Lean)](https://lefttosolve.com/programs/Computer%20science%20(Lean)) | Yes | 453 | 364 | 89 | 4 |
| 9 | [Mathematics Stack Exchange (not formalized)](https://lefttosolve.com/programs/Mathematics%20Stack%20Exchange%20(not%20formalized)) | No | 394 | 230 | 157 | 0 |
| 10 | [Wikipedia list (not formalized)](https://lefttosolve.com/programs/Wikipedia%20list%20(not%20formalized)) | No | 322 | 266 | 50 | 0 |
| 11 | [Open Problem Garden](https://lefttosolve.com/programs/Open%20Problem%20Garden) | No | 316 | 187 | 122 | 2 |
| 12 | [Green's 100 Open Problems](https://lefttosolve.com/programs/Green%27s%20100%20Open%20Problems) | Yes | 283 | 80 | 193 | 0 |
| 13 | [Papers](https://lefttosolve.com/programs/Papers) | Yes | 180 | 68 | 96 | 1 |
| 14 | [Erdős Problems (not formalized)](https://lefttosolve.com/programs/Erd%C5%91s%20Problems%20(not%20formalized)) | No | 115 | 51 | 64 | 0 |
| 15 | [arXiv papers](https://lefttosolve.com/programs/arXiv%20papers) | Yes | 105 | 27 | 74 | 2 |
| 16 | [Chemistry (Lean)](https://lefttosolve.com/programs/Chemistry%20(Lean)) | Yes | 104 | 66 | 38 | 0 |
| 17 | [Wikipedia (not formalized)](https://lefttosolve.com/programs/Wikipedia%20(not%20formalized)) | No | 60 | 45 | 13 | 0 |
| 18 | [Optimization Constants](https://lefttosolve.com/programs/Optimization%20Constants) | Yes | 31 | 6 | 19 | 0 |
| 19 | [Written on the Wall II](https://lefttosolve.com/programs/Written%20on%20the%20Wall%20II) | Yes | 31 | 3 | 28 | 0 |
| 20 | [Other](https://lefttosolve.com/programs/Other) | Yes | 29 | 11 | 18 | 0 |
| 21 | [Books](https://lefttosolve.com/programs/Books) | Yes | 26 | 11 | 14 | 0 |
| 22 | [Physics (Lean)](https://lefttosolve.com/programs/Physics%20(Lean)) | Yes | 25 | 18 | 7 | 0 |
| 23 | [AI Science Tracker (Marcello Pichini)](https://lefttosolve.com/programs/AI%20Science%20Tracker%20(Marcello%20Pichini)) | Yes | 23 | 17 | 6 | 0 |
| 24 | [MathOverflow](https://lefttosolve.com/programs/MathOverflow) | Yes | 21 | 8 | 13 | 0 |
| 25 | [Open Quantum Problems](https://lefttosolve.com/programs/Open%20Quantum%20Problems) | Yes | 20 | 16 | 4 | 0 |
| 26 | [Related to the Millennium Prize problems](https://lefttosolve.com/programs/Related%20to%20the%20Millennium%20Prize%20problems) | Yes | 15 | 6 | 2 | 0 |
| 27 | [Literature (not formalized)](https://lefttosolve.com/programs/Literature%20(not%20formalized)) | No | 14 | 13 | 1 | 0 |
| 28 | [Open problems of Krzysztof Burdzy](https://lefttosolve.com/programs/Open%20problems%20of%20Krzysztof%20Burdzy) | Yes | 11 | 5 | 6 | 0 |
| 29 | [Kourovka Notebook](https://lefttosolve.com/programs/Kourovka%20Notebook) | Yes | 9 | 4 | 3 | 0 |
| 30 | [Hilbert's Problems](https://lefttosolve.com/programs/Hilbert%27s%20Problems) | Yes | 8 | 2 | 5 | 0 |
| 31 | [Millennium Prize](https://lefttosolve.com/programs/Millennium%20Prize) | Yes | 6 | 5 | 0 | 0 |
| 32 | [Open problems in information theory (gokhanmergen)](https://lefttosolve.com/programs/Open%20problems%20in%20information%20theory%20(gokhanmergen)) | Yes | 6 | 2 | 4 | 0 |
| 33 | [Conjectures of Luc Gillibert](https://lefttosolve.com/programs/Conjectures%20of%20Luc%20Gillibert) | Yes | 3 | 1 | 2 | 0 |
| 34 | [Litt's Problems](https://lefttosolve.com/programs/Litt%27s%20Problems) | Yes | 3 | 2 | 1 | 0 |
| 35 | [Graph labeling conjectures](https://lefttosolve.com/programs/Graph%20labeling%20conjectures) | Yes | 1 | 0 | 1 | 0 |
| — | **Total (35 Programs)** | — | **63,853** | **24,550** | **38,948** | **67** |

## 4. Manual / Local Reproduction

```bash
python scripts/sync_external_registries.py --live --write-daily
# Or via justfile:
just sync-registries
```
