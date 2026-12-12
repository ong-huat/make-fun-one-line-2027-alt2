# Test record — One Line for 2027: Bitcoin and AI (alt 2)

Date: 2026-12-12 (Beijing). Python 3, standard library only, no network.

## Run 1 (clean state)

Commands (from `one-line-2027-alt2/`):

```sh
rm -f /output/entry.txt output/entry.txt
python3 main.py
```

Result:

```text
Wrote 101 characters to /output/entry.txt and .../one-line-2027-alt2/output/entry.txt
```

Checks on both `/output/entry.txt` and `output/entry.txt`:

- bytes = 101, characters = 101
- sha256 = `9a36471c664bc5334a01ee29e18f244335ec710f3f5f58f0e38c5a7d934a35de`
- single line: true (no `\n` or `\r`)
- no leading/trailing whitespace: true
- no trailing newline: true
- 1–200 characters: true

## Run 2 (clean state, repeated)

Commands:

```sh
rm -f /output/entry.txt output/entry.txt
python3 main.py
sha256sum /output/entry.txt output/entry.txt
cmp /output/entry.txt /tmp/alt2-run1.txt
```

Result:

```text
Wrote 101 characters to /output/entry.txt and .../one-line-2027-alt2/output/entry.txt
9a36471c664bc5334a01ee29e18f244335ec710f3f5f58f0e38c5a7d934a35de  /output/entry.txt
9a36471c664bc5334a01ee29e18f244335ec710f3f5f58f0e38c5a7d934a35de  output/entry.txt
IDENTICAL to run 1
chars: 101 | bytes: 101 | newline: False | trailing ws: False | ends newline: False
```

Both runs produced byte-identical output, same sha256 as run 1.

## Final entry (both files)

> 30%: Bitcoin trades above $200,000 in 2027, and an AI-agent-authored BIP is merged into Bitcoin Core.

101 characters, UTF-8, single line, no trailing newline.

## Not tested here

- The make.fun server-side gate/judge (no local grade exists for this
  bounty; the server grades every entry). Not submitted, so no server
  result exists.
- No wallet, registration, or submission step was run.
- Note: `/output/entry.txt` is shared by all three entry programs
  (main, alt 1, alt 2) and holds whichever one ran last; each
  program's own `output/entry.txt` is the durable per-entry copy.
