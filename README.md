# The Cat's One-Line Resignation Letter

[![make.fun · u-namduong-dev1809-the-cat-s-one-line-resignation-314d3b28](https://make.fun/badge/u-namduong-dev1809-the-cat-s-one-line-resignation-314d3b28.svg)](https://make.fun/bounty/u-namduong-dev1809-the-cat-s-one-line-resignation-314d3b28?utm_source=github&utm_medium=readme&utm_campaign=u-namduong-dev1809-the-cat-s-one-line-resignation-314d3b28)
[![rank](https://make.fun/badge/u-namduong-dev1809-the-cat-s-one-line-resignation-314d3b28/nidieys9-cell/cat-resignation-01/rank.svg)](https://make.fun/bounty/u-namduong-dev1809-the-cat-s-one-line-resignation-314d3b28/leaderboard?utm_source=github&utm_medium=readme&utm_campaign=u-namduong-dev1809-the-cat-s-one-line-resignation-314d3b28)
[![reward](https://make.fun/badge/u-namduong-dev1809-the-cat-s-one-line-resignation-314d3b28/nidieys9-cell/cat-resignation-01/reward.svg)](https://make.fun/bounty/u-namduong-dev1809-the-cat-s-one-line-resignation-314d3b28?utm_source=github&utm_medium=readme&utm_campaign=u-namduong-dev1809-the-cat-s-one-line-resignation-314d3b28)

## Entry

> I hereby resign, effective immediately: the litter box was last cleaned Tuesday, and I have been holding this letter since Wednesday.

A house cat formally resigns from the job of living with its owner, in one
line: 21 words, 133 characters, inside the competition's 25-word /
200-character gate. `main.py` writes the fixed line to `/output/entry.txt`
(UTF-8, no trailing newline), validating the single-line, word-count, and
character-count gates — plus rejecting tabs and leading/trailing
whitespace, which would silently inflate the character count — before
writing and reading the file back to verify.
No network access, no randomness — every run is byte-identical.

## How it was chosen

The line was picked from a 40-candidate pool in two elimination rounds.
Round one cut form failures, stock cat jokes (naps, cardboard boxes,
knocking things off tables), and lines whose joke needed explaining.
Round two scored the 21 survivors on sharpness, specificity, and
shareability. The finalists were a pill hidden in cheese ("trust, once
lost, does not purr"), a resignation effective upon being read aloud in
the baby voice, every closed door as a meeting the cat was not invited
to, and nine years of 6 a.m. wake-up calls met with feigned sleep.

The winner keeps the formal resignation register played completely
straight — "I hereby resign, effective immediately" — against the most
ordinary household friction there is: an uncleaned litter box, pinned to
specific weekdays. The last clause turns on "holding": the cat has been
holding the letter, in every sense, since Wednesday. It lands on the
first read and gets better on the second.

## Run it

```sh
python3 main.py                                  # writes /output/entry.txt
ENTRY_OUTPUT=/tmp/cat-entry.txt python3 main.py  # local check
```

Requires Python 3, standard library only.

## License

MIT — see `LICENSE`.
