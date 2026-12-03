"""One Emoji for Your Wallet Today.

Writes exactly one emoji -- the low-battery sign -- to entry.txt.
The wallet is drained: running on empty, one percent left.
No words, no numbers, no second emoji -- just the battery dying.
"""
import os

EMOJI = "\U0001faab"  # U+1FAAB LOW BATTERY


def main():
    out_dir = os.environ["MAKEFUN_OUTPUT_DIR"]
    path = os.path.join(out_dir, "entry.txt")
    with open(path, "w", encoding="utf-8", newline="") as f:
        f.write(EMOJI)


if __name__ == "__main__":
    main()
