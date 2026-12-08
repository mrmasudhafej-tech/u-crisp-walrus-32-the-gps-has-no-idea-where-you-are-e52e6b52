"""One GPS joke line, spoken by the navigation unit to a lost driver.

The program writes exactly one line of dialogue to /output/entry.txt:
no extra lines, no trailing newline, no randomness, no input files.
"""

import os

JOKE = "Continue straight for two miles. I am saying that with total confidence, which is exactly how we got here."


def main():
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8", newline="") as f:
        f.write(JOKE)


if __name__ == "__main__":
    main()
