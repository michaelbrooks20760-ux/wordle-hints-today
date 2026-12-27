"""Score Wordle opening words against every past Wordle answer.

For each opener, the script works out the exact colour pattern the opener
would show against every distinct past answer, groups the answers by
pattern, and reports:

  * avg_left  - on average, how many past answers are still possible after
                you see the colours (sum of group size squared / total)
  * worst     - the largest group, i.e. the unluckiest outcome
  * all_grey  - share of answers where the opener shows no green or yellow

Usage:
    python scripts/opener_test.py                 # the 13 default openers
    python scripts/opener_test.py CRANE TRACE     # any words you like
"""
import csv
import sys
from collections import Counter
from pathlib import Path

DATA = Path(__file__).resolve().parent.parent / "data" / "past-answers.csv"
DEFAULT = ["ROATE", "SOARE", "RAISE", "AROSE", "ARISE", "CRATE", "STARE",
           "TRACE", "SLATE", "SALET", "CRANE", "ADIEU", "AUDIO"]


def pattern(guess, answer):
    """Return Wordle colours as a string: G = green, Y = yellow, - = grey."""
    result = ["-"] * 5
    left = Counter()
    for i, (g, a) in enumerate(zip(guess, answer)):
        if g == a:
            result[i] = "G"
        else:
            left[a] += 1
    for i, g in enumerate(guess):
        if result[i] == "-" and left[g] > 0:
            result[i] = "Y"
            left[g] -= 1
    return "".join(result)


def load_answers():
    with DATA.open(newline="") as f:
        return sorted({row["answer"] for row in csv.DictReader(f)})


def score(opener, answers):
    groups = Counter(pattern(opener, a) for a in answers)
    n = len(answers)
    return {
        "opener": opener,
        "avg_left": sum(c * c for c in groups.values()) / n,
        "worst": max(groups.values()),
        "all_grey": groups.get("-----", 0) / n,
    }


def main():
    words = [w.upper() for w in sys.argv[1:]] or DEFAULT
    answers = load_answers()
    print(f"Distinct past answers: {len(answers)}\n")
    print(f"{'Opener':<8}{'Avg left':>10}{'Worst':>8}{'All grey':>10}")
    for r in sorted((score(w, answers) for w in words), key=lambda r: r["avg_left"]):
        print(f"{r['opener']:<8}{r['avg_left']:>10.1f}{r['worst']:>8}{r['all_grey']:>10.1%}")


if __name__ == "__main__":
    main()
