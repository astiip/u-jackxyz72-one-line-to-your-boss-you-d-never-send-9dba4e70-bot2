"""One unsendable line to the boss, written where the grader looks.

The joke pairs two labels from the same performance review: the praise
for the work and the excuse for the pay. Putting them side by side lets
the corporate wording indict itself, and the closing clause turns the
compliment into a resignation threat with good manners.
"""

import os

LINE = (
    "Thanks for rating me 'exceeds expectations' and my raise "
    "'meets budget'; next year I'll exceed expectations somewhere "
    "that can afford them."
)


def main() -> None:
    # The harness reads exactly this path; create it if the sandbox
    # has not, then write the single line with a trailing newline.
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as fh:
        fh.write(LINE + "\n")


if __name__ == "__main__":
    main()
