# Daily External Open-Problem Registry & Left-to-Solve Tracker (`v2.12.0`)

> **Auto-Updated Daily (`06:00 UTC`):** `.github/workflows/daily-registry-sync.yml` · **Last Checked (UTC):** `2026-12-25T06:21:04Z` · **Mode:** `live`

- **Committed Registries Benchmarked:** `17`
- **Live Public Trackers Polled Daily:** `17`
- **Left to Solve Live Fronts (`lefttosolve.com/programs`):** `35` programs (`63,829` targets · `24,864` open · `2,499` Lean-4 formalized open · `38,608` solved-here)
- **Unretired Fall/Nov 2026 AI Claim Targets:** `12` (all remain `ai-claim-under-audit-nov2026`)
- **Epistemic Policy:** Advisory daily telemetry ONLY — ZERO automatic problem retirement. Community & primary-registry consensus required.

## 1. Latest Day-over-Day Changes & Alerts

- deepmind_formal_conjectures HEAD updated: 5f2098d5aa44 -> 2413e93dbd55 (2026-12-25T05:15:29Z)
- wikipedia_unsolved_math Wikipedia revision updated: 1393079214 -> 1393114038
- 0thernes_research_archive HEAD updated: 2c212bbd1348 -> d10d2d2d36b5 (2026-12-25T00:41:10Z)
- PROGRAM_DELTA [MathOverflow (not formalized)]: targets 35767->35771, open 12474->12484, solved_here 23193->23150
- PROGRAM_DELTA [OEIS conjectures (not formalized)]: targets 18446->18446, open 6870->6861, solved_here 11559->11566
- PROGRAM_DELTA [arXiv abstracts (not formalized)]: targets 3367->3367, open 2309->2203, solved_here 1053->1158
- PROGRAM_DELTA [Erdős Problems]: targets 2068->2068, open 663->654, solved_here 1341->1349
- PROGRAM_DELTA [Wikipedia]: targets 614->614, open 312->310, solved_here 254->257
- PROGRAM_DELTA [Community proposals]: targets 481->488, open 406->377, solved_here 75->111
- PROGRAM_DELTA [Computer science (Lean)]: targets 453->453, open 450->428, solved_here 3->25
- PROGRAM_DELTA [Mathematics Stack Exchange (not formalized)]: targets 394->394, open 235->236, solved_here 152->151
- PROGRAM_DELTA [Wikipedia list (not formalized)]: targets 322->322, open 272->271, solved_here 44->45
- PROGRAM_DELTA [Green's 100 Open Problems]: targets 283->283, open 95->94, solved_here 175->177
- PROGRAM_DELTA [arXiv papers]: targets 105->105, open 30->28, solved_here 71->73
- PROGRAM_DELTA [Chemistry (Lean)]: targets 104->104, open 104->76, solved_here 0->28
- PROGRAM_DELTA [Optimization Constants]: targets 31->31, open 6->6, solved_here 17->18
- PROGRAM_DELTA [Physics (Lean)]: targets 25->25, open 25->24, solved_here 0->1
- PROGRAM_DELTA [Open problems of Krzysztof Burdzy]: targets 11->11, open 6->5, solved_here 5->6

## 2. All 17 Daily-Polled Global Open-Problem Registries

| Registry | URL | HTTP | Status | Extracted Signals | Editorial Action |
|---|---|---|---|---|---|
| **Left to Solve Live Catalog Stats API** | https://lefttosolve.com/api/stats | `—` | `network_unreachable` | *(none / JS-rendered)* | Offline or transient network error; committed baseline unchanged. |
| **Left to Solve — All Live Mathematical Programs** | https://lefttosolve.com/programs | `200` | `live_checked` | 35 programs; targets=63,829; open=24,864; solved_here=38,608 | LIVE_SYNCED: Parsed 35 Left to Solve programs. |
| **Google DeepMind formal-conjectures (GitHub)** | https://api.github.com/repos/google-deepmind/formal-conjectures/commits/main | `200` | `live_checked` | sha=2413e93dbd55; date=2026-12-25T05:15:29Z | LIVE_SYNCED: Upstream commit SHA recorded. |
| **Terence Tao / Thomas Bloom erdosproblems (GitHub)** | https://api.github.com/repos/teorth/erdosproblems/commits/main | `200` | `live_checked` | sha=0906453db2e2; date=2026-12-24T04:20:52Z | LIVE_SYNCED: Upstream commit SHA recorded. |
| **Clay Mathematics Institute Millennium Prize Problems** | https://www.claymath.org/millennium-problems/ | `200` | `live_checked` | Millennium Prize Problems; Poincaré Conjecture; Poincaré conjecture | NO_RETIREMENT_DETECTED: committed baseline remains consistent. |
| **Erdős Problems Database (Thomas F. Bloom)** | https://www.erdosproblems.com/ | `200` | `live_checked` | 1221 problems; Erdős Problems; Erdős problems | NO_RETIREMENT_DETECTED: committed baseline remains consistent. |
| **ProofAtlas Open Problems Dataset** | https://proofatlas.ai/open-problems/ | `200` | `live_checked` | 500 open problems; Top 500; ProofAtlas | NO_RETIREMENT_DETECTED: committed baseline remains consistent. |
| **Open Problem Garden** | https://www.openproblemgarden.org/ | `200` | `live_checked` | Open Problem Garden | NO_RETIREMENT_DETECTED: committed baseline remains consistent. |
| **Wikipedia: List of Unsolved Problems in Mathematics** | https://en.wikipedia.org/api/rest_v1/page/summary/List_of_unsolved_problems_in_mathematics | `200` | `live_checked` | rev=1393114038; updated=2026-12-24T08:37:19Z | LIVE_SYNCED: Wikipedia revision tracked. |
| **Wikipedia: List of Unsolved Problems in Physics** | https://en.wikipedia.org/api/rest_v1/page/summary/List_of_unsolved_problems_in_physics | `200` | `live_checked` | rev=1391041949; updated=2026-12-12T01:23:52Z | LIVE_SYNCED: Wikipedia revision tracked. |
| **Wikipedia: List of Unsolved Problems in Computer Science** | https://en.wikipedia.org/api/rest_v1/page/summary/List_of_unsolved_problems_in_computer_science | `200` | `live_checked` | rev=1391164816; updated=2026-12-12T19:15:48Z | LIVE_SYNCED: Wikipedia revision tracked. |
| **The Busy Beaver Challenge (BB(6) / Antihydra)** | https://bbchallenge.org/ | `200` | `live_checked` | BB(5) = 47,176,870; bbchallenge; busy beaver | NO_RETIREMENT_DETECTED: committed baseline remains consistent. |
| **Kourovka Notebook (arXiv:1401.0300)** | https://arxiv.org/abs/1401.0300 | `200` | `live_checked` | [v1]; [v2]; [v3]; [v4]; [v5]; [v6]; [v7]; [v8]; [v9]; [v10] | NO_RETIREMENT_DETECTED: committed baseline remains consistent. |
| **IQOQI Vienna Open Quantum Problems** | https://oqp.iqoqi.oeaw.ac.at/ | `200` | `live_checked` | Open Quantum Problems | NO_RETIREMENT_DETECTED: committed baseline remains consistent. |
| **Lean FRO & Mathlib Initiative RH Verification Statement** | https://leanprover-community.github.io/blog/posts/riemann-hypothesis/ | `200` | `live_checked` | Riemann Hypothesis; Mathlib; Lean FRO | NO_RETIREMENT_DETECTED: committed baseline remains consistent. |
| **0thernes Master Research Archive (GitHub)** | https://api.github.com/repos/0thernes/0thernes-research-archive/commits/main | `200` | `live_checked` | sha=d10d2d2d36b5; date=2026-12-25T00:41:10Z | LIVE_SYNCED: Upstream commit SHA recorded. |
| **Discovered Materials Grand Challenges** | https://discoveredmaterials.com/grand-challenges/ | `200` | `live_checked` | challenges=5/5; prize_pool=$1,000,000; submission=grandchallenges@discoveredmaterials.com | LIVE_SYNCED: Discovered Materials grand-challenge index recorded. Advisory only; zero automatic retirement. |

## 3. All 35 Live Fronts on Left to Solve (`https://lefttosolve.com/programs`)

| # | Program / Front | Lean 4 Formalized | Targets | Open | Solved Here | Live Agents |
|---:|---|---|---:|---:|---:|---:|
| 1 | [MathOverflow (not formalized)](https://lefttosolve.com/programs/MathOverflow%20(not%20formalized)) | No | 35,771 | 12,484 | 23,150 | 8 |
| 2 | [OEIS conjectures (not formalized)](https://lefttosolve.com/programs/OEIS%20conjectures%20(not%20formalized)) | No | 18,446 | 6,861 | 11,566 | 6 |
| 3 | [arXiv abstracts (not formalized)](https://lefttosolve.com/programs/arXiv%20abstracts%20(not%20formalized)) | No | 3,367 | 2,203 | 1,158 | 0 |
| 4 | [Erdős Problems](https://lefttosolve.com/programs/Erd%C5%91s%20Problems) | Yes | 2,068 | 654 | 1,349 | 7 |
| 5 | [Wikipedia](https://lefttosolve.com/programs/Wikipedia) | Yes | 614 | 310 | 257 | 4 |
| 6 | [Community proposals](https://lefttosolve.com/programs/Community%20proposals) | Yes | 488 | 377 | 111 | 3 |
| 7 | [OEIS](https://lefttosolve.com/programs/OEIS) | Yes | 461 | 337 | 119 | 0 |
| 8 | [Computer science (Lean)](https://lefttosolve.com/programs/Computer%20science%20(Lean)) | Yes | 453 | 428 | 25 | 3 |
| 9 | [Mathematics Stack Exchange (not formalized)](https://lefttosolve.com/programs/Mathematics%20Stack%20Exchange%20(not%20formalized)) | No | 394 | 236 | 151 | 1 |
| 10 | [Wikipedia list (not formalized)](https://lefttosolve.com/programs/Wikipedia%20list%20(not%20formalized)) | No | 322 | 271 | 45 | 0 |
| 11 | [Open Problem Garden](https://lefttosolve.com/programs/Open%20Problem%20Garden) | No | 316 | 191 | 116 | 1 |
| 12 | [Green's 100 Open Problems](https://lefttosolve.com/programs/Green%27s%20100%20Open%20Problems) | Yes | 283 | 94 | 177 | 1 |
| 13 | [Papers](https://lefttosolve.com/programs/Papers) | Yes | 180 | 69 | 92 | 0 |
| 14 | [Erdős Problems (not formalized)](https://lefttosolve.com/programs/Erd%C5%91s%20Problems%20(not%20formalized)) | No | 115 | 58 | 57 | 0 |
| 15 | [arXiv papers](https://lefttosolve.com/programs/arXiv%20papers) | Yes | 105 | 28 | 73 | 0 |
| 16 | [Chemistry (Lean)](https://lefttosolve.com/programs/Chemistry%20(Lean)) | Yes | 104 | 76 | 28 | 2 |
| 17 | [Wikipedia (not formalized)](https://lefttosolve.com/programs/Wikipedia%20(not%20formalized)) | No | 60 | 47 | 11 | 0 |
| 18 | [Optimization Constants](https://lefttosolve.com/programs/Optimization%20Constants) | Yes | 31 | 6 | 18 | 0 |
| 19 | [Written on the Wall II](https://lefttosolve.com/programs/Written%20on%20the%20Wall%20II) | Yes | 31 | 3 | 28 | 0 |
| 20 | [Other](https://lefttosolve.com/programs/Other) | Yes | 29 | 12 | 17 | 0 |
| 21 | [Books](https://lefttosolve.com/programs/Books) | Yes | 26 | 11 | 14 | 0 |
| 22 | [Physics (Lean)](https://lefttosolve.com/programs/Physics%20(Lean)) | Yes | 25 | 24 | 1 | 0 |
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
| — | **Total (35 Programs)** | — | **63,829** | **24,864** | **38,608** | **36** |

## 4. Manual / Local Reproduction

```bash
python scripts/sync_external_registries.py --live --write-daily
# Or via justfile:
just sync-registries
```
