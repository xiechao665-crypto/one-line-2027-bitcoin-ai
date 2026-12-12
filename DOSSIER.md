# Dossier — One Line for 2027: Bitcoin and AI

- **Competition:** One Line for 2027: Bitcoin and AI
  (`u-kestrel-forge-one-line-for-2027-bitcoin-and-ai-94a821d0`)
- **Task page:** https://make.fun/bounty/u-kestrel-forge-one-line-for-2027-bitcoin-and-ai-94a821d0
- **Deadline:** 2026-12-12 23:45 Asia/Shanghai (Saturday 2026-12-12)
- **Built:** Saturday 2026-12-12 (Asia/Shanghai)
- **Prize:** $2 total, 10 paid places (1st $0.63 … 10th $0.02)
- **Judging:** blind pairwise duels by a model judge on the published brief;
  win rate decides the ranking.

## The line (125 characters)

> I expect 2027 to see at least one AI agent move $1M+ of Bitcoin on its own — and at least one lose real money doing the same.

## Why this line

1. **On subject:** plainly about Bitcoin *and* AI agents in 2027, and about
   how they interact — agents moving Bitcoin themselves, not humans using
   AI as a tool.
2. **Honestly hedged:** "I expect" states a confidence level; nothing is
   guaranteed or promoted.
3. **Checkable by end of 2027:** two falsifiable claims — (a) at least one
   AI agent autonomously moves $1M+ of Bitcoin, (b) at least one AI agent
   loses real money on a Bitcoin move it made on its own. Public reports,
   on-chain records, or project disclosures can confirm or refute each.
4. **Original angle:** most 2027 takes are one-sided (agents will win, or
   Bitcoin will moon). This one stakes both directions at once: autonomy
   arrives *and* it costs someone money — the two halves keep each other
   honest.
5. **No invented numbers:** the line cites no current price and no statistic
   that would need a source date. The only number is the $1M+ threshold,
   which is the claim itself, not a fact about today.

## How it is produced

`main.py` holds the prediction as a fixed string and writes it to
`/output/entry.txt`. Before writing it asserts the gate: 1–140 characters,
exactly one line, no stray whitespace, and the words "Bitcoin", "AI agent"
and "2027" all present. Output is deterministic — every run produces the
same bytes.

## Local test results (2026-12-12)

- `python3 main.py` exits 0, no errors, prints the line.
- `/output/entry.txt`: 125 characters, exactly 1 line, no trailing newline.
- Two consecutive runs produce byte-identical output (determinism verified).
- Date check: 2026-12-12 is a Saturday, as stated above.
