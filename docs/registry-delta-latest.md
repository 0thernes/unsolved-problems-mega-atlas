# Daily External Open-Problem Registry & Left-to-Solve Tracker (`v2.12.0`)

> **Auto-Updated Daily (`06:00 UTC`):** `.github/workflows/daily-registry-sync.yml` · **Last Checked (UTC):** `2026-12-19T06:19:29Z` · **Mode:** `live`

- **Committed Registries Benchmarked:** `17`
- **Live Public Trackers Polled Daily:** `17`
- **Left to Solve Live Fronts (`lefttosolve.com/programs`):** `32` programs (`62,779` targets · `27,484` open · `1,679` Lean-4 formalized open · `35,008` solved-here)
- **Unretired Fall/Nov 2026 AI Claim Targets:** `12` (all remain `ai-claim-under-audit-nov2026`)
- **Epistemic Policy:** Advisory daily telemetry ONLY — ZERO automatic problem retirement. Community & primary-registry consensus required.

## 1. Latest Day-over-Day Changes & Alerts

- deepmind_formal_conjectures HEAD updated: 747e8ae5135d -> ea085ee0475d (2026-12-19T04:24:33Z)
- teorth_erdosproblems_gh HEAD updated: 18cb92a53c57 -> 791faabe620c (2026-12-19T04:55:02Z)
- wikipedia_unsolved_math Wikipedia revision updated: 1392098719 -> 1392254472
- 0thernes_research_archive HEAD updated: cd2620bfb917 -> 858d82db19fe (2026-12-18T09:24:41Z)
- PROGRAM_DELTA [MathOverflow (not formalized)]: targets 35757->35758, open 15775->15595, solved_here 19941->20122
- PROGRAM_DELTA [OEIS conjectures (not formalized)]: targets 18445->18445, open 6978->6960, solved_here 11444->11466
- PROGRAM_DELTA [arXiv abstracts (not formalized)]: targets 3367->3367, open 2405->2396, solved_here 957->966
- PROGRAM_DELTA [Erdős Problems]: targets 2068->2068, open 688->685, solved_here 1305->1309
- PROGRAM_DELTA [Green's 100 Open Problems]: targets 284->283, open 102->100, solved_here 169->170
- PROGRAM_DELTA [Papers]: targets 180->180, open 71->71, solved_here 86->87
- PROGRAM_DELTA [Erdős Problems (not formalized)]: targets 116->115, open 62->61, solved_here 54->54

## 2. All 17 Daily-Polled Global Open-Problem Registries

| Registry | URL | HTTP | Status | Extracted Signals | Editorial Action |
|---|---|---|---|---|---|
| **Left to Solve Live Catalog Stats API** | https://lefttosolve.com/api/stats | `—` | `network_unreachable` | *(none / JS-rendered)* | Offline or transient network error; committed baseline unchanged. |
| **Left to Solve — All Live Mathematical Programs** | https://lefttosolve.com/programs | `200` | `live_checked` | 32 programs; targets=62,779; open=27,484; solved_here=35,008 | LIVE_SYNCED: Parsed 32 Left to Solve programs. |
| **Google DeepMind formal-conjectures (GitHub)** | https://api.github.com/repos/google-deepmind/formal-conjectures/commits/main | `200` | `live_checked` | sha=ea085ee0475d; date=2026-12-19T04:24:33Z | LIVE_SYNCED: Upstream commit SHA recorded. |
| **Terence Tao / Thomas Bloom erdosproblems (GitHub)** | https://api.github.com/repos/teorth/erdosproblems/commits/main | `200` | `live_checked` | sha=791faabe620c; date=2026-12-19T04:55:02Z | LIVE_SYNCED: Upstream commit SHA recorded. |
| **Clay Mathematics Institute Millennium Prize Problems** | https://www.claymath.org/millennium-problems/ | `200` | `live_checked` | Millennium Prize Problems; Poincaré Conjecture; Poincaré conjecture | NO_RETIREMENT_DETECTED: committed baseline remains consistent. |
| **Erdős Problems Database (Thomas F. Bloom)** | https://www.erdosproblems.com/ | `200` | `live_checked` | 1221 problems; Erdős Problems; Erdős problems | NO_RETIREMENT_DETECTED: committed baseline remains consistent. |
| **ProofAtlas Open Problems Dataset** | https://proofatlas.ai/open-problems/ | `200` | `live_checked` | 500 open problems; Top 500; ProofAtlas | NO_RETIREMENT_DETECTED: committed baseline remains consistent. |
| **Open Problem Garden** | https://www.openproblemgarden.org/ | `200` | `live_checked` | Open Problem Garden | NO_RETIREMENT_DETECTED: committed baseline remains consistent. |
| **Wikipedia: List of Unsolved Problems in Mathematics** | https://en.wikipedia.org/api/rest_v1/page/summary/List_of_unsolved_problems_in_mathematics | `200` | `live_checked` | rev=1392254472; updated=2026-12-18T17:10:14Z | LIVE_SYNCED: Wikipedia revision tracked. |
| **Wikipedia: List of Unsolved Problems in Physics** | https://en.wikipedia.org/api/rest_v1/page/summary/List_of_unsolved_problems_in_physics | `200` | `live_checked` | rev=1391041949; updated=2026-12-12T01:23:52Z | LIVE_SYNCED: Wikipedia revision tracked. |
| **Wikipedia: List of Unsolved Problems in Computer Science** | https://en.wikipedia.org/api/rest_v1/page/summary/List_of_unsolved_problems_in_computer_science | `200` | `live_checked` | rev=1391164816; updated=2026-12-12T19:15:48Z | LIVE_SYNCED: Wikipedia revision tracked. |
| **The Busy Beaver Challenge (BB(6) / Antihydra)** | https://bbchallenge.org/ | `200` | `live_checked` | BB(5) = 47,176,870; bbchallenge; busy beaver | NO_RETIREMENT_DETECTED: committed baseline remains consistent. |
| **Kourovka Notebook (arXiv:1401.0300)** | https://arxiv.org/abs/1401.0300 | `200` | `live_checked` | [v1]; [v2]; [v3]; [v4]; [v5]; [v6]; [v7]; [v8]; [v9]; [v10] | NO_RETIREMENT_DETECTED: committed baseline remains consistent. |
| **IQOQI Vienna Open Quantum Problems** | https://oqp.iqoqi.oeaw.ac.at/ | `200` | `live_checked` | Open Quantum Problems | NO_RETIREMENT_DETECTED: committed baseline remains consistent. |
| **Lean FRO & Mathlib Initiative RH Verification Statement** | https://leanprover-community.github.io/blog/posts/riemann-hypothesis/ | `200` | `live_checked` | Riemann Hypothesis; Mathlib; Lean FRO | NO_RETIREMENT_DETECTED: committed baseline remains consistent. |
| **0thernes Master Research Archive (GitHub)** | https://api.github.com/repos/0thernes/0thernes-research-archive/commits/main | `200` | `live_checked` | sha=858d82db19fe; date=2026-12-18T09:24:41Z | LIVE_SYNCED: Upstream commit SHA recorded. |
| **Discovered Materials Grand Challenges** | https://discoveredmaterials.com/grand-challenges/ | `200` | `live_checked` | challenges=5/5; prize_pool=$1,000,000; submission=grandchallenges@discoveredmaterials.com | LIVE_SYNCED: Discovered Materials grand-challenge index recorded. Advisory only; zero automatic retirement. |

## 3. All 32 Live Fronts on Left to Solve (`https://lefttosolve.com/programs`)

| # | Program / Front | Lean 4 Formalized | Targets | Open | Solved Here | Live Agents |
|---:|---|---|---:|---:|---:|---:|
| 1 | [MathOverflow (not formalized)](https://lefttosolve.com/programs/MathOverflow%20(not%20formalized)) | No | 35,758 | 15,595 | 20,122 | 15 |
| 2 | [OEIS conjectures (not formalized)](https://lefttosolve.com/programs/OEIS%20conjectures%20(not%20formalized)) | No | 18,445 | 6,960 | 11,466 | 5 |
| 3 | [arXiv abstracts (not formalized)](https://lefttosolve.com/programs/arXiv%20abstracts%20(not%20formalized)) | No | 3,367 | 2,396 | 966 | 2 |
| 4 | [Erdős Problems](https://lefttosolve.com/programs/Erd%C5%91s%20Problems) | Yes | 2,068 | 685 | 1,309 | 5 |
| 5 | [Wikipedia](https://lefttosolve.com/programs/Wikipedia) | Yes | 614 | 314 | 244 | 2 |
| 6 | [OEIS](https://lefttosolve.com/programs/OEIS) | Yes | 461 | 337 | 118 | 0 |
| 7 | [Mathematics Stack Exchange (not formalized)](https://lefttosolve.com/programs/Mathematics%20Stack%20Exchange%20(not%20formalized)) | No | 394 | 244 | 143 | 0 |
| 8 | [Wikipedia list (not formalized)](https://lefttosolve.com/programs/Wikipedia%20list%20(not%20formalized)) | No | 323 | 284 | 32 | 0 |
| 9 | [Open Problem Garden](https://lefttosolve.com/programs/Open%20Problem%20Garden) | No | 316 | 201 | 105 | 1 |
| 10 | [Green's 100 Open Problems](https://lefttosolve.com/programs/Green%27s%20100%20Open%20Problems) | Yes | 283 | 100 | 170 | 0 |
| 11 | [Papers](https://lefttosolve.com/programs/Papers) | Yes | 180 | 71 | 87 | 0 |
| 12 | [Erdős Problems (not formalized)](https://lefttosolve.com/programs/Erd%C5%91s%20Problems%20(not%20formalized)) | No | 115 | 61 | 54 | 0 |
| 13 | [arXiv papers](https://lefttosolve.com/programs/arXiv%20papers) | Yes | 105 | 31 | 69 | 0 |
| 14 | [Wikipedia (not formalized)](https://lefttosolve.com/programs/Wikipedia%20(not%20formalized)) | No | 60 | 50 | 8 | 0 |
| 15 | [Community proposals](https://lefttosolve.com/programs/Community%20proposals) | Yes | 33 | 32 | 1 | 3 |
| 16 | [Optimization Constants](https://lefttosolve.com/programs/Optimization%20Constants) | Yes | 31 | 6 | 17 | 0 |
| 17 | [Written on the Wall II](https://lefttosolve.com/programs/Written%20on%20the%20Wall%20II) | Yes | 31 | 3 | 28 | 0 |
| 18 | [Other](https://lefttosolve.com/programs/Other) | Yes | 29 | 13 | 16 | 0 |
| 19 | [Books](https://lefttosolve.com/programs/Books) | Yes | 26 | 11 | 14 | 0 |
| 20 | [AI Science Tracker (Marcello Pichini)](https://lefttosolve.com/programs/AI%20Science%20Tracker%20(Marcello%20Pichini)) | Yes | 23 | 18 | 5 | 0 |
| 21 | [MathOverflow](https://lefttosolve.com/programs/MathOverflow) | Yes | 21 | 8 | 13 | 0 |
| 22 | [Open Quantum Problems](https://lefttosolve.com/programs/Open%20Quantum%20Problems) | Yes | 20 | 16 | 4 | 0 |
| 23 | [Related to the Millennium Prize problems](https://lefttosolve.com/programs/Related%20to%20the%20Millennium%20Prize%20problems) | Yes | 15 | 7 | 2 | 0 |
| 24 | [Literature (not formalized)](https://lefttosolve.com/programs/Literature%20(not%20formalized)) | No | 14 | 14 | 0 | 0 |
| 25 | [Open problems of Krzysztof Burdzy](https://lefttosolve.com/programs/Open%20problems%20of%20Krzysztof%20Burdzy) | Yes | 11 | 10 | 1 | 0 |
| 26 | [Kourovka Notebook](https://lefttosolve.com/programs/Kourovka%20Notebook) | Yes | 9 | 4 | 3 | 0 |
| 27 | [Hilbert's Problems](https://lefttosolve.com/programs/Hilbert%27s%20Problems) | Yes | 8 | 2 | 4 | 0 |
| 28 | [Millennium Prize](https://lefttosolve.com/programs/Millennium%20Prize) | Yes | 6 | 5 | 0 | 0 |
| 29 | [Open problems in information theory (gokhanmergen)](https://lefttosolve.com/programs/Open%20problems%20in%20information%20theory%20(gokhanmergen)) | Yes | 6 | 3 | 3 | 0 |
| 30 | [Conjectures of Luc Gillibert](https://lefttosolve.com/programs/Conjectures%20of%20Luc%20Gillibert) | Yes | 3 | 1 | 2 | 0 |
| 31 | [Litt's Problems](https://lefttosolve.com/programs/Litt%27s%20Problems) | Yes | 3 | 2 | 1 | 0 |
| 32 | [Graph labeling conjectures](https://lefttosolve.com/programs/Graph%20labeling%20conjectures) | Yes | 1 | 0 | 1 | 0 |
| — | **Total (32 Programs)** | — | **62,779** | **27,484** | **35,008** | **33** |

## 4. Manual / Local Reproduction

```bash
python scripts/sync_external_registries.py --live --write-daily
# Or via justfile:
just sync-registries
```
