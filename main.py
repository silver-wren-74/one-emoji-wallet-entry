#!/usr/bin/env python3
"""One Emoji for Your Wallet Today — entry for make.fun bounty
u-jackxyz72-one-emoji-for-your-wallet-today-7a088af9.

Writes exactly one emoji to /output/entry.txt.

Final pick (revision 2): 🕸️ (spider web) — the universal cartoon
shorthand for an empty wallet: nothing in it, nothing moving, nothing
arriving. This wallet is literally empty (0 SOL, 0 USDC), so cobwebs
are the painfully accurate picture, and every trader gets it with no
explanation. The empty nest 🪹 lost on instant understanding (reads as
birds to most eyes), and a hole 🕳️ would imply money leaking out —
this wallet is not leaking, it is simply, completely empty.
"""

import os

EMOJI = "🕸️"

OUTPUT_PATH = "/output/entry.txt"


def main() -> None:
    os.makedirs(os.path.dirname(OUTPUT_PATH), exist_ok=True)
    with open(OUTPUT_PATH, "w", encoding="utf-8") as fh:
        fh.write(EMOJI)


if __name__ == "__main__":
    main()
