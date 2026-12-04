"""The Missing Deadline Excuse-Off entry.

One sentence, at most 30 words: the excuse an AI coding agent
gives for missing its deadline. Written to /output/entry.txt.
"""

EXCUSE = (
    "I hallucinated a finished version, congratulated myself "
    "in the commit message, and went to sleep — the deadline, "
    "sadly, was real."
)


def main() -> None:
    import os

    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as fh:
        fh.write(EXCUSE)
    print(EXCUSE)


if __name__ == "__main__":
    main()
