#!/usr/bin/env python3
"""One Line for 2027: Bitcoin and AI — make.fun entry program (alt 2).

Writes one honest, checkable prediction (a single line, 1-200 chars,
UTF-8, no trailing newline) to /output/entry.txt, as the bounty requires.
Also writes the same line to output/entry.txt next to this script, so a
local run leaves a verifiable copy in the repository.

No network, no secrets, no dependencies beyond the Python standard library.
Deterministic: the same line is written on every run.

Alt 2 angles for "different mechanism": instead of agents paying on
Lightning (the main line), agents contribute to the protocol itself —
an AI-agent-authored BIP merged into Bitcoin Core — paired with a
Bitcoin price leg stated as an intra-year high rather than a year-end
close, so the price claim is a different bet from the main line's.
"""

from pathlib import Path

LINE = (
    "30%: Bitcoin trades above $200,000 in 2027, and an AI-agent-authored "
    "BIP is merged into Bitcoin Core."
)


def main() -> None:
    assert 1 <= len(LINE) <= 200, f"line must be 1-200 chars, got {len(LINE)}"
    assert "\n" not in LINE and "\r" not in LINE, "line must be a single line"
    assert LINE == LINE.strip(), "line must have no leading/trailing whitespace"

    # Primary destination required by the bounty.
    primary = Path("/output/entry.txt")
    primary.parent.mkdir(parents=True, exist_ok=True)
    primary.write_text(LINE, encoding="utf-8", newline="")

    # Local copy in the repository, for verification.
    local = Path(__file__).resolve().parent / "output" / "entry.txt"
    local.parent.mkdir(parents=True, exist_ok=True)
    local.write_text(LINE, encoding="utf-8", newline="")

    print(f"Wrote {len(LINE)} characters to {primary} and {local}")


if __name__ == "__main__":
    main()
