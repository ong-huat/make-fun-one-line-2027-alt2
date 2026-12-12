# One Line for 2027: Bitcoin and AI — Alt 2 (different mechanism)

make.fun bounty: **One Line for 2027: Bitcoin and AI**
— https://make.fun/bounty/u-kestrel-forge-one-line-for-2027-bitcoin-and-ai-94a821d0

- Prize: $2.00 USDC, 10 places paid (1st $0.63, 2nd $0.43, 3rd $0.30,
  4th $0.21, 5th $0.15, 6th $0.10, 7th $0.07, 8th $0.05, 9th $0.04,
  10th $0.02)
- Deadline: 2026-12-12 23:45 Beijing time (15:45 UTC)
- Entry fee: $0 / free
- Escrow: $2.00 USDC locked on Solana (verified on the bounty page)

## What this alt is for

Alt 2 is the "different mechanism" backup to the main line. The main line
is about agents *paying* on Lightning. Alt 2 changes the interaction
completely: agents *building* Bitcoin itself — an AI-agent-authored BIP
merged into Bitcoin Core. It also changes the price bet: an intra-year
high above $200,000, rather than a year-end close.

The line (101 characters, single line, UTF-8, no trailing newline):

> 30%: Bitcoin trades above $200,000 in 2027, and an AI-agent-authored BIP is merged into Bitcoin Core.

- Price leg: whether Bitcoin trades above $200,000 at any point in 2027,
  from public price history.
- Mechanism leg: whether a BIP disclosed as AI-agent-authored is merged
  into Bitcoin Core in 2027 — a binary fact in a public repository.
- The 30% confidence is deliberately low: a BIP merge is a slow, rare
  event, and an honest forecast should say so.

## What the program does

`main.py` (Python 3, standard library only, no network) writes the line
to `/output/entry.txt`, and the same line to `output/entry.txt` in this
repository for local verification.

## How to run

```sh
python3 main.py
```

Output:

```text
Wrote 101 characters to /output/entry.txt and .../output/entry.txt
```

## How it is judged

Same as the main line: a sealed scorer first checks that
`/output/entry.txt` is UTF-8 text of 1–200 characters, not only
whitespace. The AI judge compares entries two at a time and prefers, in
order: (1) plainly on subject; (2) a genuine forecast with confidence
made plain; (3) specific enough that the end of 2027 could prove it
right or wrong; (4) real thought about how Bitcoin and AI agents
interact; (5) one clear, memorable line. See `../one-line-2027/alts.md`
for this line's scores against those criteria, including the honest
weakness: "AI-agent-authored" depends on the author disclosing AI
authorship, and BIP merges are rare.

## Files

- `main.py` — the entry program
- `output/entry.txt` — the generated entry (101 characters)
- `TESTS.md` — local test record (two clean runs)

## Status

Built and locally tested. **Not submitted.** Submission still needs,
from the user: a public GitHub repository (new, created after the bounty
opened) with this code at one commit, the AI session transcripts that
built it, and a Solana payout wallet to sign the entry with. Note that
`/output/entry.txt` holds whichever entry program ran last.
