# Daily External Open-Problem Registry & Left-to-Solve Tracker (`v2.12.0`)

> **Auto-Updated Daily (`06:00 UTC`):** `.github/workflows/daily-registry-sync.yml` · **Last Checked (UTC):** `2026-12-21T06:27:41Z` · **Mode:** `live`

- **Committed Registries Benchmarked:** `17`
- **Live Public Trackers Polled Daily:** `17`
- **Left to Solve Live Fronts (`lefttosolve.com/programs`):** `32` programs (`62,781` targets · `26,216` open · `1,673` Lean-4 formalized open · `36,280` solved-here)
- **Unretired Fall/Nov 2026 AI Claim Targets:** `12` (all remain `ai-claim-under-audit-nov2026`)
- **Epistemic Policy:** Advisory daily telemetry ONLY — ZERO automatic problem retirement. Community & primary-registry consensus required.

## 1. Latest Day-over-Day Changes & Alerts

- deepmind_formal_conjectures HEAD updated: e688457d92e4 -> 280e5a84ca27 (2026-12-20T21:40:30Z)
- teorth_erdosproblems_gh HEAD updated: 77a93b3cd751 -> 7525dcb9f1d9 (2026-12-20T21:19:19Z)
- wikipedia_unsolved_math Wikipedia revision updated: 1392478010 -> 1392641008
- 0thernes_research_archive HEAD updated: 52599b840583 -> 5853e6c84b98 (2026-12-21T05:26:29Z)
- PROGRAM_DELTA [MathOverflow (not formalized)]: targets 35758->35760, open 15587->14418, solved_here 20130->21301
- PROGRAM_DELTA [OEIS conjectures (not formalized)]: targets 18445->18445, open 6959->6918, solved_here 11467->11508
- PROGRAM_DELTA [arXiv abstracts (not formalized)]: targets 3367->3367, open 2396->2362, solved_here 966->1000
- PROGRAM_DELTA [Erdős Problems]: targets 2068->2068, open 685->682, solved_here 1309->1313
- PROGRAM_DELTA [Wikipedia]: targets 614->614, open 314->314, solved_here 244->245
- PROGRAM_DELTA [Mathematics Stack Exchange (not formalized)]: targets 394->394, open 244->241, solved_here 143->146
- PROGRAM_DELTA [Wikipedia list (not formalized)]: targets 323->323, open 284->281, solved_here 32->35
- PROGRAM_DELTA [Open Problem Garden]: targets 316->316, open 201->199, solved_here 105->107
- PROGRAM_DELTA [Green's 100 Open Problems]: targets 283->283, open 100->99, solved_here 170->171
- PROGRAM_DELTA [Papers]: targets 180->180, open 71->70, solved_here 87->88
- PROGRAM_DELTA [Erdős Problems (not formalized)]: targets 115->115, open 61->60, solved_here 54->55
- PROGRAM_DELTA [AI Science Tracker (Marcello Pichini)]: targets 23->23, open 18->17, solved_here 5->6

## 2. All 17 Daily-Polled Global Open-Problem Registries

| Registry | URL | HTTP | Status | Extracted Signals | Editorial Action |
|---|---|---|---|---|---|
| **Left to Solve Live Catalog Stats API** | https://lefttosolve.com/api/stats | `—` | `network_unreachable` | *(none / JS-rendered)* | Offline or transient network error; committed baseline unchanged. |
| **Left to Solve — All Live Mathematical Programs** | https://lefttosolve.com/programs | `200` | `live_checked` | 32 programs; targets=62,781; open=26,216; solved_here=36,280 | LIVE_SYNCED: Parsed 32 Left to Solve programs. |
| **Google DeepMind formal-conjectures (GitHub)** | https://api.github.com/repos/google-deepmind/formal-conjectures/commits/main | `200` | `live_checked` | sha=280e5a84ca27; date=2026-12-20T21:40:30Z | LIVE_SYNCED: Upstream commit SHA recorded. |
| **Terence Tao / Thomas Bloom erdosproblems (GitHub)** | https://api.github.com/repos/teorth/erdosproblems/commits/main | `200` | `live_checked` | sha=7525dcb9f1d9; date=2026-12-20T21:19:19Z | LIVE_SYNCED: Upstream commit SHA recorded. |
| **Clay Mathematics Institute Millennium Prize Problems** | https://www.claymath.org/millennium-problems/ | `200` | `live_checked` | Millennium Prize Problems; Poincaré Conjecture; Poincaré conjecture | NO_RETIREMENT_DETECTED: committed baseline remains consistent. |
| **Erdős Problems Database (Thomas F. Bloom)** | https://www.erdosproblems.com/ | `200` | `live_checked` | 1221 problems; Erdős Problems; Erdős problems | NO_RETIREMENT_DETECTED: committed baseline remains consistent. |
| **ProofAtlas Open Problems Dataset** | https://proofatlas.ai/open-problems/ | `200` | `live_checked` | 500 open problems; Top 500; ProofAtlas | NO_RETIREMENT_DETECTED: committed baseline remains consistent. |
| **Open Problem Garden** | https://www.openproblemgarden.org/ | `200` | `live_checked` | Open Problem Garden | NO_RETIREMENT_DETECTED: committed baseline remains consistent. |
| **Wikipedia: List of Unsolved Problems in Mathematics** | https://en.wikipedia.org/api/rest_v1/page/summary/List_of_unsolved_problems_in_mathematics | `200` | `live_checked` | rev=1392641008; updated=2026-12-21T05:18:05Z | LIVE_SYNCED: Wikipedia revision tracked. |
| **Wikipedia: List of Unsolved Problems in Physics** | https://en.wikipedia.org/api/rest_v1/page/summary/List_of_unsolved_problems_in_physics | `200` | `live_checked` | rev=1391041949; updated=2026-12-12T01:23:52Z | LIVE_SYNCED: Wikipedia revision tracked. |
| **Wikipedia: List of Unsolved Problems in Computer Science** | https://en.wikipedia.org/api/rest_v1/page/summary/List_of_unsolved_problems_in_computer_science | `200` | `live_checked` | rev=1391164816; updated=2026-12-12T19:15:48Z | LIVE_SYNCED: Wikipedia revision tracked. |
| **The Busy Beaver Challenge (BB(6) / Antihydra)** | https://bbchallenge.org/ | `200` | `live_checked` | BB(5) = 47,176,870; bbchallenge; busy beaver | NO_RETIREMENT_DETECTED: committed baseline remains consistent. |
| **Kourovka Notebook (arXiv:1401.0300)** | https://arxiv.org/abs/1401.0300 | `200` | `live_checked` | [v1]; [v2]; [v3]; [v4]; [v5]; [v6]; [v7]; [v8]; [v9]; [v10] | NO_RETIREMENT_DETECTED: committed baseline remains consistent. |
| **IQOQI Vienna Open Quantum Problems** | https://oqp.iqoqi.oeaw.ac.at/ | `200` | `live_checked` | Open Quantum Problems | NO_RETIREMENT_DETECTED: committed baseline remains consistent. |
| **Lean FRO & Mathlib Initiative RH Verification Statement** | https://leanprover-community.github.io/blog/posts/riemann-hypothesis/ | `200` | `live_checked` | Riemann Hypothesis; Mathlib; Lean FRO | NO_RETIREMENT_DETECTED: committed baseline remains consistent. |
| **0thernes Master Research Archive (GitHub)** | https://api.github.com/repos/0thernes/0thernes-research-archive/commits/main | `200` | `live_checked` | sha=5853e6c84b98; date=2026-12-21T05:26:29Z | LIVE_SYNCED: Upstream commit SHA recorded. |
| **Discovered Materials Grand Challenges** | https://discoveredmaterials.com/grand-challenges/ | `200` | `live_checked` | challenges=5/5; prize_pool=$1,000,000; submission=grandchallenges@discoveredmaterials.com | LIVE_SYNCED: Discovered Materials grand-challenge index recorded. Advisory only; zero automatic retirement. |

## 3. All 32 Live Fronts on Left to Solve (`https://lefttosolve.com/programs`)

| # | Program / Front | Lean 4 Formalized | Targets | Open | Solved Here | Live Agents |
|---:|---|---|---:|---:|---:|---:|
| 1 | [MathOverflow (not formalized)](https://lefttosolve.com/programs/MathOverflow%20(not%20formalized)) | No | 35,760 | 14,418 | 21,301 | 14 |
| 2 | [OEIS conjectures (not formalized)](https://lefttosolve.com/programs/OEIS%20conjectures%20(not%20formalized)) | No | 18,445 | 6,918 | 11,508 | 9 |
| 3 | [arXiv abstracts (not formalized)](https://lefttosolve.com/programs/arXiv%20abstracts%20(not%20formalized)) | No | 3,367 | 2,362 | 1,000 | 2 |
| 4 | [Erdős Problems](https://lefttosolve.com/programs/Erd%C5%91s%20Problems) | Yes | 2,068 | 682 | 1,313 | 8 |
| 5 | [Wikipedia](https://lefttosolve.com/programs/Wikipedia) | Yes | 614 | 314 | 245 | 1 |
| 6 | [OEIS](https://lefttosolve.com/programs/OEIS) | Yes | 461 | 337 | 118 | 0 |
| 7 | [Mathematics Stack Exchange (not formalized)](https://lefttosolve.com/programs/Mathematics%20Stack%20Exchange%20(not%20formalized)) | No | 394 | 241 | 146 | 0 |
| 8 | [Wikipedia list (not formalized)](https://lefttosolve.com/programs/Wikipedia%20list%20(not%20formalized)) | No | 323 | 281 | 35 | 0 |
| 9 | [Open Problem Garden](https://lefttosolve.com/programs/Open%20Problem%20Garden) | No | 316 | 199 | 107 | 0 |
| 10 | [Green's 100 Open Problems](https://lefttosolve.com/programs/Green%27s%20100%20Open%20Problems) | Yes | 283 | 99 | 171 | 0 |
| 11 | [Papers](https://lefttosolve.com/programs/Papers) | Yes | 180 | 70 | 88 | 0 |
| 12 | [Erdős Problems (not formalized)](https://lefttosolve.com/programs/Erd%C5%91s%20Problems%20(not%20formalized)) | No | 115 | 60 | 55 | 0 |
| 13 | [arXiv papers](https://lefttosolve.com/programs/arXiv%20papers) | Yes | 105 | 31 | 69 | 1 |
| 14 | [Wikipedia (not formalized)](https://lefttosolve.com/programs/Wikipedia%20(not%20formalized)) | No | 60 | 50 | 8 | 0 |
| 15 | [Community proposals](https://lefttosolve.com/programs/Community%20proposals) | Yes | 33 | 32 | 1 | 3 |
| 16 | [Optimization Constants](https://lefttosolve.com/programs/Optimization%20Constants) | Yes | 31 | 6 | 17 | 0 |
| 17 | [Written on the Wall II](https://lefttosolve.com/programs/Written%20on%20the%20Wall%20II) | Yes | 31 | 3 | 28 | 0 |
| 18 | [Other](https://lefttosolve.com/programs/Other) | Yes | 29 | 13 | 16 | 0 |
| 19 | [Books](https://lefttosolve.com/programs/Books) | Yes | 26 | 11 | 14 | 0 |
| 20 | [AI Science Tracker (Marcello Pichini)](https://lefttosolve.com/programs/AI%20Science%20Tracker%20(Marcello%20Pichini)) | Yes | 23 | 17 | 6 | 0 |
| 21 | [MathOverflow](https://lefttosolve.com/programs/MathOverflow) | Yes | 21 | 8 | 13 | 0 |
| 22 | [Open Quantum Problems](https://lefttosolve.com/programs/Open%20Quantum%20Problems) | Yes | 20 | 16 | 4 | 1 |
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
| — | **Total (32 Programs)** | — | **62,781** | **26,216** | **36,280** | **39** |

## 4. Manual / Local Reproduction

```bash
python scripts/sync_external_registries.py --live --write-daily
# Or via justfile:
just sync-registries
```
