# Wordle Hints Today: past answers dataset and opener test

Every past Wordle answer in one CSV file, plus a small Python script that scores any opening word against all of them. The numbers in this repo are the same ones published on [Wordle Hints Today](https://wordlehintsstoday.com/), so you can check our results or run your own.

## What is in this repo

| Path | What it is |
|---|---|
| [`data/past-answers.csv`](data/past-answers.csv) | Wordle #0 (CIGAR, 19 June 2021) to #2016 (REACT, 26 December 2026): puzzle number, date and answer |
| [`scripts/opener_test.py`](scripts/opener_test.py) | Scores opening words against every distinct past answer. Standard library only, no installs needed |

## Quick facts from the data

- **2,017 puzzles, 1,982 different words.** 35 answers have been used twice. The first repeat was CIGAR, which returned as #1689 on 2 February 2026.
- **Most common letters** across the 1,982 words: E, A, R, O, T, L, I, S, N, C.
- **Most common first letter:** S (297 words), then C (168) and B (146).
- **Most common last letter:** E (391 words), then Y (285) and T (223).
- **31.3% of answers repeat a letter** (620 words), so do not rule out doubles.

## Opener test results

For each opener, the script works out the exact colours it would show against each of the 1,982 distinct answers and groups the answers that would look the same. *Avg left* is how many answers are still possible on average after the first guess. Lower is better.

| Opener | Avg left | Worst case | No green or yellow |
|---|---:|---:|---:|
| ROATE | 47.7 | 144 | 7.3% |
| SOARE | 50.7 | 149 | 7.5% |
| RAISE | 52.4 | 148 | 7.5% |
| AROSE | 54.4 | 149 | 7.5% |
| ARISE | 54.6 | 148 | 7.5% |
| CRATE | 58.9 | 189 | 9.5% |
| STARE | 59.3 | 189 | 9.5% |
| TRACE | 59.6 | 189 | 9.5% |
| SLATE | 59.8 | 183 | 9.2% |
| SALET | 61.8 | 183 | 9.2% |
| CRANE | 63.9 | 202 | 10.2% |
| ADIEU | 103.9 | 229 | 7.1% |
| AUDIO | 155.2 | 363 | 7.7% |

Common consonants (R, S, T, L) do more work than vowels. That is why vowel-heavy AUDIO and ADIEU, two very popular openers, come last.

## Run it yourself

```bash
python scripts/opener_test.py                # the 13 openers above
python scripts/opener_test.py CRANE PLANT    # any words you want to compare
```

Python 3.8 or newer. The script only uses the standard library.

## More Wordle help

- [Today's Wordle hints](https://wordlehintsstoday.com/): step-by-step, spoiler-free clues
- [Best Wordle starting words](https://wordlehintsstoday.com/best-wordle-starting-words/): the full write-up of this test
- [Past Wordle answers](https://wordlehintsstoday.com/past-wordle-answers/): searchable archive by date and word
- [Wordle strategy guide](https://wordlehintsstoday.com/wordle-strategy-guide/) and [hard mode guide](https://wordlehintsstoday.com/wordle-hard-mode/)

## Notes

Maintained by the team behind Wordle Hints Today. Wordle is a trademark of The New York Times Company; this project is not affiliated with or endorsed by it. The script is released under the MIT licence (see `LICENSE`).
