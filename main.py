"""Funniest CAPTCHA One-Liner — make.fun entry.

Writes the winning one-liner to /output/entry.txt (stdlib only, deterministic).
"""

import os

LINE = 'You clicked "I\'m not a robot" in 0.04 seconds. Even humans take time to lie.'


def main():
    out_dir = "/output"
    os.makedirs(out_dir, exist_ok=True)
    path = os.path.join(out_dir, "entry.txt")
    with open(path, "w", encoding="utf-8") as f:
        f.write(LINE + "\n")
    os.chmod(path, 0o644)


if __name__ == "__main__":
    main()
