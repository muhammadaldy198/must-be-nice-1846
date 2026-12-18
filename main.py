from pathlib import Path

# Grandma contingency, different cluster from church ladies:
# she has started commenting from your account, and the cousin
# is meant to feel it. External actor, status change, sign-off,
# and the passive-aggression lands in the last four words.
LINE = (
    "Your cousin posted his new house. I commented 'must be nice' "
    "from your account so he knows. Love, Grandma"
)


def main() -> None:
    if not 1 <= len(LINE) <= 120:
        raise ValueError("line must be 1 to 120 characters")
    if LINE != LINE.strip() or "\n" in LINE or "\t" in LINE:
        raise ValueError("line must be one trimmed line")
    if "must be nice" not in LINE or "your account" not in LINE:
        raise ValueError("the borrowed account is the joke")
    if not LINE.endswith("Love, Grandma"):
        raise ValueError("grandma signs her texts")
    out = Path("/output/entry.txt")
    out.parent.mkdir(parents=True, exist_ok=True)
    out.write_text(LINE, encoding="utf-8")


if __name__ == "__main__":
    main()
