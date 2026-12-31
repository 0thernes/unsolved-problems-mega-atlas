# Daily External Open-Problem Registry & Left-to-Solve Tracker (`v2.12.0`)

> **Auto-Updated Daily (`06:00 UTC`):** `.github/workflows/daily-registry-sync.yml` · **Last Checked (UTC):** `2026-12-31T06:22:15Z` · **Mode:** `live`

- **Committed Registries Benchmarked:** `17`
- **Live Public Trackers Polled Daily:** `17`
- **Left to Solve Live Fronts (`lefttosolve.com/programs`):** `36` programs (`65,220` targets · `19,160` open · `2,106` Lean-4 formalized open · `45,901` solved-here)
- **Unretired Fall/Nov 2026 AI Claim Targets:** `12` (all remain `ai-claim-under-audit-nov2026`)
- **Epistemic Policy:** Advisory daily telemetry ONLY — ZERO automatic problem retirement. Community & primary-registry consensus required.

## 1. Latest Day-over-Day Changes & Alerts

- deepmind_formal_conjectures HEAD updated: 53841f2d323f -> 384a0d0e79b0 (2026-12-30T10:37:41Z)
- 0thernes_research_archive HEAD updated: 596109aba7ad -> a996423e1832 (2026-12-30T08:29:13Z)
- PROGRAM_DELTA [MathOverflow (not formalized)]: targets 36299->36461, open 7191->7303, solved_here 29099->29149
- PROGRAM_DELTA [OEIS conjectures (not formalized)]: targets 18744->18925, open 7037->7063, solved_here 11692->11847
- PROGRAM_DELTA [arXiv abstracts (not formalized)]: targets 3429->3484, open 1954->1947, solved_here 1473->1535
- PROGRAM_DELTA [Erdős Problems]: targets 2068->2068, open 592->589, solved_here 1430->1434
- PROGRAM_DELTA [Wikipedia]: targets 614->614, open 298->292, solved_here 276->286
- PROGRAM_DELTA [Community proposals]: targets 503->504, open 286->281, solved_here 217->223
- PROGRAM_DELTA [OEIS]: targets 461->461, open 331->330, solved_here 126->127
- PROGRAM_DELTA [Computer science (Lean)]: targets 455->455, open 301->297, solved_here 154->158
- PROGRAM_DELTA [Mathematics Stack Exchange (not formalized)]: targets 409->412, open 229->226, solved_here 173->179
- PROGRAM_DELTA [Wikipedia list (not formalized)]: targets 327->328, open 251->244, solved_here 71->81
- PROGRAM_DELTA [Green's 100 Open Problems]: targets 283->283, open 72->72, solved_here 203->204
- PROGRAM_DELTA [Papers]: targets 180->180, open 67->67, solved_here 101->102
- PROGRAM_DELTA [Erdős Problems (not formalized)]: targets 115->115, open 47->46, solved_here 68->69
- PROGRAM_DELTA [Chemistry (Lean)]: targets 104->104, open 46->45, solved_here 58->59
- PROGRAM_DELTA [Wikipedia (not formalized)]: targets 60->60, open 43->39, solved_here 15->20
- PROGRAM_DELTA [Books]: targets 26->26, open 10->9, solved_here 16->17
- PROGRAM_DELTA [Physics (Lean)]: targets 25->25, open 17->15, solved_here 8->10
- PROGRAM_DELTA [Open Quantum Problems]: targets 20->20, open 14->13, solved_here 6->7
- PROGRAM_DELTA [Hilbert's Problems]: targets 8->8, open 1->1, solved_here 6->7

## 2. All 17 Daily-Polled Global Open-Problem Registries

| Registry | URL | HTTP | Status | Extracted Signals | Editorial Action |
|---|---|---|---|---|---|
| **Left to Solve Live Catalog Stats API** | https://lefttosolve.com/api/stats | `—` | `network_unreachable` | *(none / JS-rendered)* | Offline or transient network error; committed baseline unchanged. |
| **Left to Solve — All Live Mathematical Programs** | https://lefttosolve.com/programs | `200` | `live_checked` | 36 programs; targets=65,220; open=19,160; solved_here=45,901 | LIVE_SYNCED: Parsed 36 Left to Solve programs. |
| **Google DeepMind formal-conjectures (GitHub)** | https://api.github.com/repos/google-deepmind/formal-conjectures/commits/main | `200` | `live_checked` | sha=384a0d0e79b0; date=2026-12-30T10:37:41Z | LIVE_SYNCED: Upstream commit SHA recorded. |
| **Terence Tao / Thomas Bloom erdosproblems (GitHub)** | https://api.github.com/repos/teorth/erdosproblems/commits/main | `200` | `live_checked` | sha=b3337ebac109; date=2026-12-29T16:41:54Z | LIVE_SYNCED: Upstream commit SHA recorded. |
| **Clay Mathematics Institute Millennium Prize Problems** | https://www.claymath.org/millennium-problems/ | `200` | `live_checked` | Millennium Prize Problems; Poincaré Conjecture; Poincaré conjecture | NO_RETIREMENT_DETECTED: committed baseline remains consistent. |
| **Erdős Problems Database (Thomas F. Bloom)** | https://www.erdosproblems.com/ | `200` | `live_checked` | 1221 problems; Erdős Problems; Erdős problems | NO_RETIREMENT_DETECTED: committed baseline remains consistent. |
| **ProofAtlas Open Problems Dataset** | https://proofatlas.ai/open-problems/ | `200` | `live_checked` | 500 open problems; Top 500; ProofAtlas | NO_RETIREMENT_DETECTED: committed baseline remains consistent. |
| **Open Problem Garden** | https://www.openproblemgarden.org/ | `200` | `live_checked` | Open Problem Garden | NO_RETIREMENT_DETECTED: committed baseline remains consistent. |
| **Wikipedia: List of Unsolved Problems in Mathematics** | https://en.wikipedia.org/api/rest_v1/page/summary/List_of_unsolved_problems_in_mathematics | `200` | `live_checked` | rev=1393922968; updated=2026-12-29T21:37:53Z | LIVE_SYNCED: Wikipedia revision tracked. |
| **Wikipedia: List of Unsolved Problems in Physics** | https://en.wikipedia.org/api/rest_v1/page/summary/List_of_unsolved_problems_in_physics | `200` | `live_checked` | rev=1393909647; updated=2026-12-29T20:14:12Z | LIVE_SYNCED: Wikipedia revision tracked. |
| **Wikipedia: List of Unsolved Problems in Computer Science** | https://en.wikipedia.org/api/rest_v1/page/summary/List_of_unsolved_problems_in_computer_science | `200` | `live_checked` | rev=1393924821; updated=2026-12-29T21:48:16Z | LIVE_SYNCED: Wikipedia revision tracked. |
| **The Busy Beaver Challenge (BB(6) / Antihydra)** | https://bbchallenge.org/ | `200` | `live_checked` | BB(5) = 47,176,870; bbchallenge; busy beaver | NO_RETIREMENT_DETECTED: committed baseline remains consistent. |
| **Kourovka Notebook (arXiv:1401.0300)** | https://arxiv.org/abs/1401.0300 | `200` | `live_checked` | [v1]; [v2]; [v3]; [v4]; [v5]; [v6]; [v7]; [v8]; [v9]; [v10] | NO_RETIREMENT_DETECTED: committed baseline remains consistent. |
| **IQOQI Vienna Open Quantum Problems** | https://oqp.iqoqi.oeaw.ac.at/ | `200` | `live_checked` | Open Quantum Problems | NO_RETIREMENT_DETECTED: committed baseline remains consistent. |
| **Lean FRO & Mathlib Initiative RH Verification Statement** | https://leanprover-community.github.io/blog/posts/riemann-hypothesis/ | `200` | `live_checked` | Riemann Hypothesis; Mathlib; Lean FRO | NO_RETIREMENT_DETECTED: committed baseline remains consistent. |
| **0thernes Master Research Archive (GitHub)** | https://api.github.com/repos/0thernes/0thernes-research-archive/commits/main | `200` | `live_checked` | sha=a996423e1832; date=2026-12-30T08:29:13Z | LIVE_SYNCED: Upstream commit SHA recorded. |
| **Discovered Materials Grand Challenges** | https://discoveredmaterials.com/grand-challenges/ | `200` | `live_checked` | challenges=5/5; prize_pool=$1,000,000; submission=grandchallenges@discoveredmaterials.com | LIVE_SYNCED: Discovered Materials grand-challenge index recorded. Advisory only; zero automatic retirement. |

## 3. All 36 Live Fronts on Left to Solve (`https://lefttosolve.com/programs`)

| # | Program / Front | Lean 4 Formalized | Targets | Open | Solved Here | Live Agents |
|---:|---|---|---:|---:|---:|---:|
| 1 | [MathOverflow (not formalized)](https://lefttosolve.com/programs/MathOverflow%20(not%20formalized)) | No | 36,461 | 7,303 | 29,149 | 9 |
| 2 | [OEIS conjectures (not formalized)](https://lefttosolve.com/programs/OEIS%20conjectures%20(not%20formalized)) | No | 18,925 | 7,063 | 11,847 | 16 |
| 3 | [arXiv abstracts (not formalized)](https://lefttosolve.com/programs/arXiv%20abstracts%20(not%20formalized)) | No | 3,484 | 1,947 | 1,535 | 5 |
| 4 | [Erdős Problems](https://lefttosolve.com/programs/Erd%C5%91s%20Problems) | Yes | 2,068 | 589 | 1,434 | 2 |
| 5 | [Wikipedia](https://lefttosolve.com/programs/Wikipedia) | Yes | 614 | 292 | 286 | 3 |
| 6 | [Community proposals](https://lefttosolve.com/programs/Community%20proposals) | Yes | 504 | 281 | 223 | 12 |
| 7 | [OEIS](https://lefttosolve.com/programs/OEIS) | Yes | 461 | 330 | 127 | 2 |
| 8 | [Computer science (Lean)](https://lefttosolve.com/programs/Computer%20science%20(Lean)) | Yes | 455 | 297 | 158 | 5 |
| 9 | [Mathematics Stack Exchange (not formalized)](https://lefttosolve.com/programs/Mathematics%20Stack%20Exchange%20(not%20formalized)) | No | 412 | 226 | 179 | 0 |
| 10 | [Wikipedia list (not formalized)](https://lefttosolve.com/programs/Wikipedia%20list%20(not%20formalized)) | No | 328 | 244 | 81 | 1 |
| 11 | [Open Problem Garden](https://lefttosolve.com/programs/Open%20Problem%20Garden) | No | 316 | 174 | 137 | 1 |
| 12 | [Green's 100 Open Problems](https://lefttosolve.com/programs/Green%27s%20100%20Open%20Problems) | Yes | 283 | 72 | 204 | 1 |
| 13 | [Papers](https://lefttosolve.com/programs/Papers) | Yes | 180 | 67 | 102 | 0 |
| 14 | [Erdős Problems (not formalized)](https://lefttosolve.com/programs/Erd%C5%91s%20Problems%20(not%20formalized)) | No | 115 | 46 | 69 | 0 |
| 15 | [arXiv papers](https://lefttosolve.com/programs/arXiv%20papers) | Yes | 105 | 26 | 75 | 0 |
| 16 | [Chemistry (Lean)](https://lefttosolve.com/programs/Chemistry%20(Lean)) | Yes | 104 | 45 | 59 | 0 |
| 17 | [Neurology (Lean)](https://lefttosolve.com/programs/Neurology%20(Lean)) | Yes | 63 | 1 | 62 | 0 |
| 18 | [Wikipedia (not formalized)](https://lefttosolve.com/programs/Wikipedia%20(not%20formalized)) | No | 60 | 39 | 20 | 0 |
| 19 | [Optimization Constants](https://lefttosolve.com/programs/Optimization%20Constants) | Yes | 31 | 5 | 24 | 0 |
| 20 | [Written on the Wall II](https://lefttosolve.com/programs/Written%20on%20the%20Wall%20II) | Yes | 31 | 3 | 28 | 0 |
| 21 | [Other](https://lefttosolve.com/programs/Other) | Yes | 29 | 11 | 18 | 0 |
| 22 | [Books](https://lefttosolve.com/programs/Books) | Yes | 26 | 9 | 17 | 0 |
| 23 | [Physics (Lean)](https://lefttosolve.com/programs/Physics%20(Lean)) | Yes | 25 | 15 | 10 | 0 |
| 24 | [AI Science Tracker (Marcello Pichini)](https://lefttosolve.com/programs/AI%20Science%20Tracker%20(Marcello%20Pichini)) | Yes | 23 | 16 | 7 | 0 |
| 25 | [MathOverflow](https://lefttosolve.com/programs/MathOverflow) | Yes | 21 | 8 | 13 | 0 |
| 26 | [Open Quantum Problems](https://lefttosolve.com/programs/Open%20Quantum%20Problems) | Yes | 20 | 13 | 7 | 0 |
| 27 | [Related to the Millennium Prize problems](https://lefttosolve.com/programs/Related%20to%20the%20Millennium%20Prize%20problems) | Yes | 15 | 6 | 3 | 1 |
| 28 | [Literature (not formalized)](https://lefttosolve.com/programs/Literature%20(not%20formalized)) | No | 14 | 12 | 2 | 0 |
| 29 | [Open problems of Krzysztof Burdzy](https://lefttosolve.com/programs/Open%20problems%20of%20Krzysztof%20Burdzy) | Yes | 11 | 5 | 6 | 0 |
| 30 | [Kourovka Notebook](https://lefttosolve.com/programs/Kourovka%20Notebook) | Yes | 9 | 4 | 4 | 0 |
| 31 | [Hilbert's Problems](https://lefttosolve.com/programs/Hilbert%27s%20Problems) | Yes | 8 | 1 | 7 | 0 |
| 32 | [Millennium Prize](https://lefttosolve.com/programs/Millennium%20Prize) | Yes | 6 | 5 | 0 | 0 |
| 33 | [Open problems in information theory (gokhanmergen)](https://lefttosolve.com/programs/Open%20problems%20in%20information%20theory%20(gokhanmergen)) | Yes | 6 | 2 | 4 | 0 |
| 34 | [Conjectures of Luc Gillibert](https://lefttosolve.com/programs/Conjectures%20of%20Luc%20Gillibert) | Yes | 3 | 1 | 2 | 0 |
| 35 | [Litt's Problems](https://lefttosolve.com/programs/Litt%27s%20Problems) | Yes | 3 | 2 | 1 | 0 |
| 36 | [Graph labeling conjectures](https://lefttosolve.com/programs/Graph%20labeling%20conjectures) | Yes | 1 | 0 | 1 | 0 |
| — | **Total (36 Programs)** | — | **65,220** | **19,160** | **45,901** | **58** |

## 4. Manual / Local Reproduction

```bash
python scripts/sync_external_registries.py --live --write-daily
# Or via justfile:
just sync-registries
```
