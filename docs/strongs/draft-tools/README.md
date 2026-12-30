# Drafting Strong's tags (Mark onward)

Working files for the Mark draft. Nothing here changes the Bible text or `RV1865.wpl.xlsx`.

- `MRK-draft.txt`: the draft. `Spanish=3.4` means Greek words 3 and 4 of that verse; `?` marks a doubt; `« »` words of Jesus;
  `14@12` means word 12 of verse 14. Numbers come from the Greek, so they cannot be mistyped.
- `MAT-blind-test.txt`: Matthew 8, 17 and 28, tagged without seeing the existing tags.
- `lib.py`, `rows.py`: read the USFM, the spreadsheet and Robinson's Textus Receptus (byztxt/greektext-textus-receptus).
- `b.py`, `flag.py`: second pass, a statistical word alignment trained on the whole New Testament.
- `chk.py`: every Greek word used once, Spanish rebuilds exactly, comparison with Matthew. `out.py`: review workbook.
- `compare.py`: blind test against the spreadsheet.

The scripts use the working paths `/tmp/w` and `/tmp/gk/tr`; adjust them before running.

`MRK-draft.txt` now holds all 16 chapters. Mark 1 was reviewed without corrections; Mark 2–16 wait for review.
`out2.py` builds the review workbook for Mark 2–16.

Blind test (2026-12-29, against commit 1cd9079): 1,348 places compared, 11 mistakes in the draft (0.8%), 8 of them caught by the
checks, plus one speech (8:2) wrongly marked as words of Jesus.
Lessons: added `su` stays untagged and 3588 stays on the noun; `no` before `a nadie` also takes 3367; `de` or `a` standing for
the article gets its own row.

## Recheck of Mark 1–16 (2026-12-30)
The checks used on Mateo (`/mnt/project-files/strongs/checks/`) adapted to the draft format. Paths are hard-coded to `/tmp/w` and `/tmp/ck`.
`check_load.py` was named `mk.py`; the other `check_*.py` files import it under that name.
- `check_mswap.py` (needs `check_al3.py`): swapped numbers, 579 flags read, no swap found.
- `check_mkjv.py`: against the KJV with Strong's.
- `check_words.py`: Spanish wordings under each number that Mateo does not have.
- `check_mp4.py`: prepositions, conjunctions and pronouns against their Greek position.
- `check_form2.py`: Greek forms where Mateo's number differs from Robinson's.
Corrected: 11:13 (686), 13:23 (4280), 14:41 (3063), 15:47 (4226). Robinson's file carries another number there; see `FIX` in `lib.py`.
Ten places wait for the "Strong's own entry" decision (sheet 7 of the review workbook).
