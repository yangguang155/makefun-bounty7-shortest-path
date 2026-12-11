[![make.fun · u-hamsyh-shortest-path-blitz-fastest-solver-wins-2c8a95d6](https://make.fun/badge/u-hamsyh-shortest-path-blitz-fastest-solver-wins-2c8a95d6.svg)](https://make.fun/bounty/u-hamsyh-shortest-path-blitz-fastest-solver-wins-2c8a95d6?utm_source=github&utm_medium=readme&utm_campaign=u-hamsyh-shortest-path-blitz-fastest-solver-wins-2c8a95d6)
[![rank](https://make.fun/badge/u-hamsyh-shortest-path-blitz-fastest-solver-wins-2c8a95d6/yangguang155/makefun-bounty7-shortest-path/rank.svg)](https://make.fun/bounty/u-hamsyh-shortest-path-blitz-fastest-solver-wins-2c8a95d6/leaderboard?utm_source=github&utm_medium=readme&utm_campaign=u-hamsyh-shortest-path-blitz-fastest-solver-wins-2c8a95d6)
[![reward](https://make.fun/badge/u-hamsyh-shortest-path-blitz-fastest-solver-wins-2c8a95d6/yangguang155/makefun-bounty7-shortest-path/reward.svg)](https://make.fun/bounty/u-hamsyh-shortest-path-blitz-fastest-solver-wins-2c8a95d6?utm_source=github&utm_medium=readme&utm_campaign=u-hamsyh-shortest-path-blitz-fastest-solver-wins-2c8a95d6)

# Entry package — bounty 7 (shortest path blitz) — READY EXCEPT kit + repo + wallet

Bounty: Shortest Path Blitz: Fastest Solver Wins
Deadline: Sun Dec 13 2026 07:00 CST (Sat Dec 12 2026 23:00 UTC)
Entry fee: $0 (free) — submissions/day limit unknown, check at submit time

## Contents (this folder)

- `main.py` — entry program (python3.13 runtime, stdlib only). Reads one
  graph case from stdin, writes one shortest-path answer per query to
  stdout (-1 when unreachable). Dijkstra with heapq, queries grouped by
  source with early stop. Tested offline 2026-12-11 ~20:35 CST: 258/258
  random + edge cases passed vs a Floyd-Warshall reference.
- `LICENSE` — MIT, copyright 2026 yangguang155.
- `SESSION.md` — build session record (rules, algorithm, test results,
  timing, assumptions to verify).
- `makefun-run.json` — DRAFT run record (schema unconfirmed, see below).
- `README.md` — this file.

## NOT in this package (must be completed before submitting)

1. **Starter kit contents** — RULES.txt, cli/makefun.mjs, cli/site.json,
   competition.yaml, harness/. No kit was downloaded or unpacked in this
   session (offline build). At repo creation, fetch the kit and unpack it
   into the repo — normally via
   `node <kit>/cli/makefun.mjs init --license MIT --keypair <file>`.
   Only proceed with the kit if the owner explicitly approves processing it.
2. **Transcript bundle** — the kit CLI's `bundle` command produces the
   .tar.gz transcript; it could not be generated here for the same reason.
   Alternative: submit the session files (SESSION.md) + a valid
   makefun-run.json. The makefun-run.json in this package is a best-effort
   draft — its schema must be confirmed/regenerated with the kit CLI.
3. **Public GitHub repo + commit SHA** — repo must be created AFTER the
   bounty opened, root must contain main.py, repo must be public.
4. **Linked Solana wallet** — required to sign the entry ("make.fun entry v1")
   at submit time. Not yet linked to @yangguang155 (wallet login failed a
   security check on 2026-12-11 evening; owner to decide the next route).
5. **Verify the I/O + indexing assumptions** — per the brief, main.py reads
   stdin and writes stdout; node ids are auto-detected as 1-based only if
   some id equals N. If the kit harness expects /output/entry.txt or a
   fixed indexing, adapt main.py before submitting. Also confirm the
   submissions/day limit at /api/competitions/<slug>.
