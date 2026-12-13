"""Entry for the AI Coworker One-Liner Sprint on make.fun.

Writes one funny line about working with an AI coworker to
/output/entry.txt. The gate allows 1 to 120 characters.
"""

# Speed is the setup; the apology is the joke.
SETUP = "My AI coworker wrote my report in nine seconds,"
PUNCHLINE = "then spent nine minutes apologizing for the font."
LINE = f"{SETUP} {PUNCHLINE}"

assert 1 <= len(LINE) <= 120, len(LINE)


def main() -> None:
    with open("/output/entry.txt", "w", encoding="utf-8") as f:
        f.write(LINE)


if __name__ == "__main__":
    main()
