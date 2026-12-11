# Build session record — bounty 7 (shortest path blitz)

Bounty: Shortest Path Blitz: Fastest Solver Wins
make.fun slug: `u-hamsyh-shortest-path-blitz-fastest-solver-wins-2c8a95d6`
Prize: $2. Entry fee: $0 (free).
Deadline: Sat Dec 12 2026 23:00 UTC (= Sun Dec 13 2026 07:00 CST).
Account: @yangguang155 (GitHub yangguang155)
Built: 2026-12-11 ~20:35 CST (2026-12-11 12:35 UTC) by Muse (Meta AI agent),
subagent session cfcc90be-6513-4b6c-a5e2-9be3fa33e3d5, offline only — no
network fetches, no kit download, no GitHub, no wallet. The bounty brief
(entry fee $0, deadline, stdin/stdout format) was verified from the make.fun
bounty page at 2026-12-11 20:18 CST by the parent agent.

## Rules (from the brief)

- Python 3.13 program, single-source shortest path on large sparse
  directed graphs, non-negative integer edge weights.
- One case arrives on stdin: one line with N, M and Q, then M lines
  u v w (directed edge u->v weight w), then Q lines s t (queries).
- Output: for every query one line with the exact minimum total weight
  from s to t, or -1 when unreachable.
- Least CPU time among exact entries wins.

## Algorithm

`main.py` runs Dijkstra with heapq, grouping queries by source so
Dijkstra runs once per distinct source instead of once per query, and
each run stops early as soon as every target for that source has been
settled. Duplicate targets per source are deduped. Duplicate edges,
self-loops and zero-weight edges are handled naturally by Dijkstra
(non-negative weights). Fast buffered I/O (`sys.stdin.buffer.read` +
one int parse); answers are written in query order.

## Node-indexing assumption (verify at submit time!)

The brief does not state 0-based or 1-based node ids. `main.py`
auto-detects: if any node id equals N (and none is 0) the input is
treated as 1-based and converted; otherwise it is treated as 0-based.
Ids strictly inside 1..N-1 are ambiguous and default to 0-based. Check
the starter kit / RULES.txt / harness at submit time and pin this down.

## Tests (offline, Python 3.12.3 on this VM; target runtime is 3.13)

Test script: /tmp/test_shortest.py. Reference: Floyd-Warshall on small
graphs.

- Random small 0-based graphs (n<=12, incl. zero-weight edges,
  self-loops, duplicate edges, unreachable pairs) vs Floyd-Warshall:
  200/200 passed.
- 1-based detection: same graphs relabelled +1: 50/50 passed.
- Edge cases (single node; no edges; all-zero weights; duplicate edges;
  self-loops; weights up to 10^12; directed one-way pairs; cycles):
  8/8 passed.
- Total: 258/258 passed, 0 failures.

Timing smoke tests (same VM):

- N=100,000, M=300,000, Q=1,000 with 5 distinct sources: 2.68 s
  (947/1000 queries reachable).
- N=5,000, M=20,000, Q=200 with 200 distinct sources: 0.79 s.

## Assumptions / things to verify at submit time

- Per the brief, the program reads one case from stdin and writes
  answers to stdout. If the starter kit's harness instead expects
  /output/entry.txt (as the text-bounty gate did), main.py must be
  adapted — check the kit / RULES.txt first.
- Node indexing (see above): auto-detection is a guess; pin it down
  from the kit/harness.
- Submission limits (e.g. max submissions/day): unknown — check
  /api/competitions/<slug> at submit time.
- No starter kit was downloaded or unpacked in this session (offline
  only, per instructions); kit contents are NOT in this package.

## What is still missing before submission

- The starter kit contents (RULES.txt, cli/makefun.mjs, cli/site.json,
  competition.yaml, harness/) must be added to the repo at creation time,
  normally via `node <kit>/cli/makefun.mjs init --license MIT --keypair <file>`.
- A transcript bundle (.tar.gz from `makefun.mjs bundle`) OR session files +
  a valid makefun-run.json. This package ships the session file + a draft
  makefun-run.json whose schema is unconfirmed.
- The public GitHub repo itself (must be created after the bounty opened)
  and the commit SHA.
- A Solana wallet linked to @yangguang155, to sign the entry
  ("make.fun entry v1") at submit time. Note: as of 2026-12-11 evening the
  wallet is NOT connected — the CLI wallet-login step failed a security
  check, so the owner is to decide the next route.
