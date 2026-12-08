#!/usr/bin/env python3
"""One Bold Line: Crypto and AI Predictions for 2027.

Writes a single bold, checkable prediction about crypto and AI in 2027
to $MAKEFUN_OUTPUT_DIR/entry.txt (defaults to /output).
"""

import os

ENTRY = (
    "By the end of 2027, autonomous AI agents will pay more in on-chain "
    "gas fees than all human users combined \u2014 and no one will be able "
    "to tell the wallets apart."
)


def main() -> None:
    if not ENTRY.strip():
        raise SystemExit("ENTRY must not be blank")
    if not 1 <= len(ENTRY) <= 200:
        raise SystemExit(
            f"ENTRY must be 1-200 characters, got {len(ENTRY)}"
        )
    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    os.makedirs(out_dir, exist_ok=True)
    path = os.path.join(out_dir, "entry.txt")
    with open(path, "w", encoding="utf-8") as f:
        f.write(ENTRY)
    print(path)


if __name__ == "__main__":
    main()
