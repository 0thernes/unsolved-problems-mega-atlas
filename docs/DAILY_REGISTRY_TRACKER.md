# Daily External Open-Problem Registry & Left-to-Solve Tracker (`v2.12.0`)

> **Auto-Updated Daily (`06:00 UTC`):** `.github/workflows/daily-registry-sync.yml` · **Last Checked (UTC):** `2027-01-02T06:20:39Z` · **Mode:** `live`

- **Committed Registries Benchmarked:** `17`
- **Live Public Trackers Polled Daily:** `17`
- **Left to Solve Live Fronts (`lefttosolve.com/programs`):** `36` programs (`70,151` targets · `19,631` open · `2,085` Lean-4 formalized open · `50,319` solved-here)
- **Unretired Fall/Nov 2026 AI Claim Targets:** `12` (all remain `ai-claim-under-audit-nov2026`)
- **Epistemic Policy:** Advisory daily telemetry ONLY — ZERO automatic problem retirement. Community & primary-registry consensus required.

## 1. Latest Day-over-Day Changes & Alerts

- deepmind_formal_conjectures HEAD updated: 384a0d0e79b0 -> 8f887c20fab7 (2027-01-01T17:30:00Z)
- teorth_erdosproblems_gh HEAD updated: b3337ebac109 -> 56ea6c9180c5 (2027-01-01T16:52:25Z)
- wikipedia_unsolved_math Wikipedia revision updated: 1393922968 -> 1394448407
- 0thernes_research_archive HEAD updated: a996423e1832 -> c468208c7d6f (2026-12-31T16:01:55Z)
- PROGRAM_DELTA [MathOverflow (not formalized)]: targets 36461->40196, open 7303->7651, solved_here 29149->32531
- PROGRAM_DELTA [OEIS conjectures (not formalized)]: targets 18925->19756, open 7063->7136, solved_here 11847->12581
- PROGRAM_DELTA [arXiv abstracts (not formalized)]: targets 3484->3787, open 1947->2009, solved_here 1535->1770
- PROGRAM_DELTA [Erdős Problems]: targets 2068->2068, open 589->586, solved_here 1434->1439
- PROGRAM_DELTA [Wikipedia]: targets 614->614, open 292->292, solved_here 286->287
- PROGRAM_DELTA [Community proposals]: targets 504->504, open 281->279, solved_here 223->225
- PROGRAM_DELTA [OEIS]: targets 461->461, open 330->329, solved_here 127->128
- PROGRAM_DELTA [Mathematics Stack Exchange (not formalized)]: targets 412->456, open 226->235, solved_here 179->212
- PROGRAM_DELTA [Computer science (Lean)]: targets 455->455, open 297->291, solved_here 158->164
- PROGRAM_DELTA [Wikipedia list (not formalized)]: targets 328->331, open 244->242, solved_here 81->81
- PROGRAM_DELTA [Open Problem Garden]: targets 316->325, open 174->175, solved_here 137->143
- PROGRAM_DELTA [Green's 100 Open Problems]: targets 283->283, open 72->70, solved_here 204->206
- PROGRAM_DELTA [Erdős Problems (not formalized)]: targets 115->120, open 46->47, solved_here 69->73
- PROGRAM_DELTA [Chemistry (Lean)]: targets 104->104, open 45->44, solved_here 59->60
- PROGRAM_DELTA [Wikipedia (not formalized)]: targets 60->60, open 39->38, solved_here 20->21
- PROGRAM_DELTA [Optimization Constants]: targets 31->31, open 5->5, solved_here 24->25
- PROGRAM_DELTA [Physics (Lean)]: targets 25->25, open 15->14, solved_here 10->11
- PROGRAM_DELTA [AI Science Tracker (Marcello Pichini)]: targets 23->23, open 16->15, solved_here 7->7
- PROGRAM_DELTA [MathOverflow]: targets 21->21, open 8->7, solved_here 13->13
- PROGRAM_DELTA [Open Quantum Problems]: targets 20->20, open 13->10, solved_here 7->10
- PROGRAM_DELTA [Literature (not formalized)]: targets 14->15, open 12->13, solved_here 2->2

## 2. All 17 Daily-Polled Global Open-Problem Registries

| Registry | URL | HTTP | Status | Extracted Signals | Editorial Action |
|---|---|---|---|---|---|
| **Left to Solve Live Catalog Stats API** | https://lefttosolve.com/api/stats | `—` | `network_unreachable` | *(none / JS-rendered)* | Offline or transient network error; committed baseline unchanged. |
| **Left to Solve — All Live Mathematical Programs** | https://lefttosolve.com/programs | `200` | `live_checked` | 36 programs; targets=70,151; open=19,631; solved_here=50,319 | LIVE_SYNCED: Parsed 36 Left to Solve programs. |
| **Google DeepMind formal-conjectures (GitHub)** | https://api.github.com/repos/google-deepmind/formal-conjectures/commits/main | `200` | `live_checked` | sha=8f887c20fab7; date=2027-01-01T17:30:00Z | LIVE_SYNCED: Upstream commit SHA recorded. |
| **Terence Tao / Thomas Bloom erdosproblems (GitHub)** | https://api.github.com/repos/teorth/erdosproblems/commits/main | `200` | `live_checked` | sha=56ea6c9180c5; date=2027-01-01T16:52:25Z | LIVE_SYNCED: Upstream commit SHA recorded. |
| **Clay Mathematics Institute Millennium Prize Problems** | https://www.claymath.org/millennium-problems/ | `200` | `live_checked` | Millennium Prize Problems; Poincaré Conjecture; Poincaré conjecture | NO_RETIREMENT_DETECTED: committed baseline remains consistent. |
| **Erdős Problems Database (Thomas F. Bloom)** | https://www.erdosproblems.com/ | `200` | `live_checked` | 1221 problems; Erdős Problems; Erdős problems | NO_RETIREMENT_DETECTED: committed baseline remains consistent. |
| **ProofAtlas Open Problems Dataset** | https://proofatlas.ai/open-problems/ | `200` | `live_checked` | 500 open problems; Top 500; ProofAtlas | NO_RETIREMENT_DETECTED: committed baseline remains consistent. |
| **Open Problem Garden** | https://www.openproblemgarden.org/ | `200` | `live_checked` | 424 open problems; Open Problem Garden | NO_RETIREMENT_DETECTED: committed baseline remains consistent. |
| **Wikipedia: List of Unsolved Problems in Mathematics** | https://en.wikipedia.org/api/rest_v1/page/summary/List_of_unsolved_problems_in_mathematics | `200` | `live_checked` | rev=1394448407; updated=2027-01-01T22:55:11Z | LIVE_SYNCED: Wikipedia revision tracked. |
| **Wikipedia: List of Unsolved Problems in Physics** | https://en.wikipedia.org/api/rest_v1/page/summary/List_of_unsolved_problems_in_physics | `200` | `live_checked` | rev=1393909647; updated=2026-12-29T20:14:12Z | LIVE_SYNCED: Wikipedia revision tracked. |
| **Wikipedia: List of Unsolved Problems in Computer Science** | https://en.wikipedia.org/api/rest_v1/page/summary/List_of_unsolved_problems_in_computer_science | `200` | `live_checked` | rev=1393924821; updated=2026-12-29T21:48:16Z | LIVE_SYNCED: Wikipedia revision tracked. |
| **The Busy Beaver Challenge (BB(6) / Antihydra)** | https://bbchallenge.org/ | `200` | `live_checked` | BB(5) = 47,176,870; bbchallenge; busy beaver | NO_RETIREMENT_DETECTED: committed baseline remains consistent. |
| **Kourovka Notebook (arXiv:1401.0300)** | https://arxiv.org/abs/1401.0300 | `200` | `live_checked` | [v1]; [v2]; [v3]; [v4]; [v5]; [v6]; [v7]; [v8]; [v9]; [v10] | NO_RETIREMENT_DETECTED: committed baseline remains consistent. |
| **IQOQI Vienna Open Quantum Problems** | https://oqp.iqoqi.oeaw.ac.at/ | `200` | `live_checked` | Open Quantum Problems | NO_RETIREMENT_DETECTED: committed baseline remains consistent. |
| **Lean FRO & Mathlib Initiative RH Verification Statement** | https://leanprover-community.github.io/blog/posts/riemann-hypothesis/ | `200` | `live_checked` | Riemann Hypothesis; Mathlib; Lean FRO | NO_RETIREMENT_DETECTED: committed baseline remains consistent. |
| **0thernes Master Research Archive (GitHub)** | https://api.github.com/repos/0thernes/0thernes-research-archive/commits/main | `200` | `live_checked` | sha=c468208c7d6f; date=2026-12-31T16:01:55Z | LIVE_SYNCED: Upstream commit SHA recorded. |
| **Discovered Materials Grand Challenges** | https://discoveredmaterials.com/grand-challenges/ | `200` | `live_checked` | challenges=5/5; prize_pool=$1,000,000; submission=grandchallenges@discoveredmaterials.com | LIVE_SYNCED: Discovered Materials grand-challenge index recorded. Advisory only; zero automatic retirement. |

## 3. All 36 Live Fronts on Left to Solve (`https://lefttosolve.com/programs`)

| # | Program / Front | Lean 4 Formalized | Targets | Open | Solved Here | Live Agents |
|---:|---|---|---:|---:|---:|---:|
| 1 | [MathOverflow (not formalized)](https://lefttosolve.com/programs/MathOverflow%20(not%20formalized)) | No | 40,196 | 7,651 | 32,531 | 5 |
| 2 | [OEIS conjectures (not formalized)](https://lefttosolve.com/programs/OEIS%20conjectures%20(not%20formalized)) | No | 19,756 | 7,136 | 12,581 | 9 |
| 3 | [arXiv abstracts (not formalized)](https://lefttosolve.com/programs/arXiv%20abstracts%20(not%20formalized)) | No | 3,787 | 2,009 | 1,770 | 4 |
| 4 | [Erdős Problems](https://lefttosolve.com/programs/Erd%C5%91s%20Problems) | Yes | 2,068 | 586 | 1,439 | 1 |
| 5 | [Wikipedia](https://lefttosolve.com/programs/Wikipedia) | Yes | 614 | 292 | 287 | 5 |
| 6 | [Community proposals](https://lefttosolve.com/programs/Community%20proposals) | Yes | 504 | 279 | 225 | 4 |
| 7 | [OEIS](https://lefttosolve.com/programs/OEIS) | Yes | 461 | 329 | 128 | 1 |
| 8 | [Mathematics Stack Exchange (not formalized)](https://lefttosolve.com/programs/Mathematics%20Stack%20Exchange%20(not%20formalized)) | No | 456 | 235 | 212 | 1 |
| 9 | [Computer science (Lean)](https://lefttosolve.com/programs/Computer%20science%20(Lean)) | Yes | 455 | 291 | 164 | 0 |
| 10 | [Wikipedia list (not formalized)](https://lefttosolve.com/programs/Wikipedia%20list%20(not%20formalized)) | No | 331 | 242 | 81 | 1 |
| 11 | [Open Problem Garden](https://lefttosolve.com/programs/Open%20Problem%20Garden) | No | 325 | 175 | 143 | 2 |
| 12 | [Green's 100 Open Problems](https://lefttosolve.com/programs/Green%27s%20100%20Open%20Problems) | Yes | 283 | 70 | 206 | 1 |
| 13 | [Papers](https://lefttosolve.com/programs/Papers) | Yes | 180 | 67 | 102 | 0 |
| 14 | [Erdős Problems (not formalized)](https://lefttosolve.com/programs/Erd%C5%91s%20Problems%20(not%20formalized)) | No | 120 | 47 | 73 | 0 |
| 15 | [arXiv papers](https://lefttosolve.com/programs/arXiv%20papers) | Yes | 105 | 26 | 75 | 0 |
| 16 | [Chemistry (Lean)](https://lefttosolve.com/programs/Chemistry%20(Lean)) | Yes | 104 | 44 | 60 | 0 |
| 17 | [Neurology (Lean)](https://lefttosolve.com/programs/Neurology%20(Lean)) | Yes | 63 | 1 | 62 | 0 |
| 18 | [Wikipedia (not formalized)](https://lefttosolve.com/programs/Wikipedia%20(not%20formalized)) | No | 60 | 38 | 21 | 0 |
| 19 | [Optimization Constants](https://lefttosolve.com/programs/Optimization%20Constants) | Yes | 31 | 5 | 25 | 0 |
| 20 | [Written on the Wall II](https://lefttosolve.com/programs/Written%20on%20the%20Wall%20II) | Yes | 31 | 3 | 28 | 0 |
| 21 | [Other](https://lefttosolve.com/programs/Other) | Yes | 29 | 11 | 18 | 0 |
| 22 | [Books](https://lefttosolve.com/programs/Books) | Yes | 26 | 9 | 17 | 0 |
| 23 | [Physics (Lean)](https://lefttosolve.com/programs/Physics%20(Lean)) | Yes | 25 | 14 | 11 | 1 |
| 24 | [AI Science Tracker (Marcello Pichini)](https://lefttosolve.com/programs/AI%20Science%20Tracker%20(Marcello%20Pichini)) | Yes | 23 | 15 | 7 | 0 |
| 25 | [MathOverflow](https://lefttosolve.com/programs/MathOverflow) | Yes | 21 | 7 | 13 | 0 |
| 26 | [Open Quantum Problems](https://lefttosolve.com/programs/Open%20Quantum%20Problems) | Yes | 20 | 10 | 10 | 0 |
| 27 | [Literature (not formalized)](https://lefttosolve.com/programs/Literature%20(not%20formalized)) | No | 15 | 13 | 2 | 1 |
| 28 | [Related to the Millennium Prize problems](https://lefttosolve.com/programs/Related%20to%20the%20Millennium%20Prize%20problems) | Yes | 15 | 6 | 3 | 0 |
| 29 | [Open problems of Krzysztof Burdzy](https://lefttosolve.com/programs/Open%20problems%20of%20Krzysztof%20Burdzy) | Yes | 11 | 5 | 6 | 0 |
| 30 | [Kourovka Notebook](https://lefttosolve.com/programs/Kourovka%20Notebook) | Yes | 9 | 4 | 4 | 0 |
| 31 | [Hilbert's Problems](https://lefttosolve.com/programs/Hilbert%27s%20Problems) | Yes | 8 | 1 | 7 | 0 |
| 32 | [Millennium Prize](https://lefttosolve.com/programs/Millennium%20Prize) | Yes | 6 | 5 | 0 | 0 |
| 33 | [Open problems in information theory (gokhanmergen)](https://lefttosolve.com/programs/Open%20problems%20in%20information%20theory%20(gokhanmergen)) | Yes | 6 | 2 | 4 | 0 |
| 34 | [Conjectures of Luc Gillibert](https://lefttosolve.com/programs/Conjectures%20of%20Luc%20Gillibert) | Yes | 3 | 1 | 2 | 0 |
| 35 | [Litt's Problems](https://lefttosolve.com/programs/Litt%27s%20Problems) | Yes | 3 | 2 | 1 | 0 |
| 36 | [Graph labeling conjectures](https://lefttosolve.com/programs/Graph%20labeling%20conjectures) | Yes | 1 | 0 | 1 | 0 |
| — | **Total (36 Programs)** | — | **70,151** | **19,631** | **50,319** | **36** |

## 4. Manual / Local Reproduction

```bash
python scripts/sync_external_registries.py --live --write-daily
# Or via justfile:
just sync-registries
```
