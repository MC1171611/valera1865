# Mateo — Strong's WPL spreadsheet review

Source: `docs/strongs/RV1865.wpl.xlsx`, sheet `MAT` (also contains a `2JN` sheet in the same layout and an empty `Sheet1`).
Reviewed 2026-12-02 on branch `mateo-strongs-wpl`.

**Review status: corrections applied 2026-12-29**, approved by Vince: form numbers became dictionary numbers, and the 186
rows in `MAT-number-corrections.csv` were corrected. The tables below are kept as the record of the first review. In the tables, "Row" means the value in the spreadsheet's `Line` column.

## Spreadsheet layout

| Column | Content |
|---|---|
| Line | Row number (has gaps; not reliable as a key) |
| WJ | `TRUE` when the row is words of Jesus |
| USFM | Structural lines: `\id`, `\toc1-3`, `\mt`, `\cl`, `\c`, `\v` |
| WPL | Spanish word or phrase (may contain `\add…\add*`, `\sc…\sc*`, `¶`, punctuation) |
| Strongs ×4 | Greek Strong's numbers (1–4 per phrase) |

About 16,000 word rows; 330 have no Strong's number (mostly `\add` words and `¶`).

> **Update 2026-12-02:** the book files were replaced by the Paratext export (`USFM/41MATESrv1865.SFM`,
> spelling update included), and the spreadsheet's WPL words were then updated to the new spellings
> (237 cells in `MAT`, 3 in `2JN`; Strong's numbers and WJ marks untouched). All 1,107 Mateo lines and
> all 21 lines of 2 Juan now rebuild identically from the spreadsheet. Notes from that update:
>
> - 9:36 `derramadas`→`derramados`, `esparcidas,`→`esparcidos,` (wording correction in the text).
> - 18:3 `que sino`→`que si no` (still one row, 1437 3361).
> - 5:1 `\add Jesús\add*`→`Jesús`; the row remains untagged (no Ἰησοῦς in the Greek). Decide whether it needs a number.
> - 2 Juan: `solo`→`sólo` follows the exported text (an accent added, not removed); check in Paratext.
>
> The section below is the original comparison with the old file, kept for reference.

> **Update 2026-12-29:** every number was compared, verse by verse, with Robinson's tagged Textus Receptus
> (<https://github.com/byztxt/greektext-textus-receptus>, public domain). It found many more typing slips than the
> tables below: valid numbers that belong to another word (3:11 `agua` 520 for 5204). All proposals, including the ones
> below, are in **`MAT-number-corrections.csv`**: 186 rows (182 Mateo, 4 2 Juan). 184 are applied; two
> added a second article by mistake and were withdrawn (4:23, 17:8). That file replaces the
> "Likely" columns below, which predate the conversion to dictionary numbers.
>
> - Second pass, the same day: a blind re-tagging of chapters 8, 17 and 28 led to 97 more corrected rows, at the end of the
>   same CSV. 71 used 3004 or 3708 where the Greek form belongs to 2036 (said), 1492 (saw), 2396 or 3700, mostly in chapters 18-28;
>   18 rows (9 pairs) had their numbers swapped with a neighbouring row (8:13 `su` | `criado`); 8 rows moved an article to its contraction.
> - Third correction, approved by Vince 2026-12-29: 8 rows in six verses (1:25, 5:25, 6:17, 13:24, 19:9, 22:3), at the end of
>   the same CSV.
> - Words of Jesus: 14 rows that lacked the mark now have it: 4:10 `Vete,`, 14:16, 14:18, 26:25 `Tú lo has dicho.` and
>   28:9 `Tengáis gozo.`
> - Limit of the check: it finds a number whose Greek word is not in the verse, or is used more often than the Greek
>   has it. It does not find two numbers swapped inside one verse.
> - Names and the article (section 12, item 3): 723 names compared. In 5 the Greek has the article and the row lacked 3588
>   (3:9, 3:16, 8:10, 15:1, 21:27); they are in the CSV. The other names without 3588 follow the Greek.
> - Neighbouring rows with the same number (item 4): only 6:25 and 24:21 are errors; both are in the CSV.
> - 5:38 `a los antiguos:` has no Greek behind it in this text, and neither do 5:1 `Jesús` and 1:19 `como`: they can
>   stay untagged. 25:42 `me` is a real slip: its number is on the next row.

## Text differences vs. the old `USFM/41_MAT_RV1865.usfm`

1,102 of 1,107 lines rebuild identically. The spreadsheet is older in these 5; **the repo text wins**:

| Ref | Spreadsheet | Repo |
|---|---|---|
| 5:1 | `\add Jesús\add*` | Jesús (not marked as added) |
| 8:17 | El tomó | Él tomó |
| 20:23 | El les dice | Él les dice |
| 21:16 | Si: | Sí: |
| 22:43 | El les dice | Él les dice |

## Invalid Strong's numbers (Greek ends at 5624)

"Likely" values are unverified guesses from the Greek text; check before applying.

| Ref | Row | WPL | Value(s) | Likely |
|---|---|---|---|---|
| 6:16 | 3091 | que ayunan. | 35822 | 3522 |
| 6:31 | 3444 | o | 22288 | 2228 |
| 8:32 | 4740 | de los | 33588 | 3588 |
| 10:15 | 5871 | os | 8213 | 5213 |
| 13:30 | 8878 | allegádlo | 48863 | 4863 |
| 15:33 | 10831 | tantos | 6118 | 5118 |
| 16:7 | 11085 | tomamos | 32983 | 2983 |
| 17:4 | 11679 | otra. | 11520 | 1520 |
| 17:27 | 12145 | porque | 24443 | 2443 |
| 19:15 | 13313 | las manos, | 3588, 8495 | 3588, 5495 |
| 20:10 | 13843 | los primeros, | 33588, 4413 | 3588, 4413 |
| 20:12 | 13891 | el calor | 35588, 2742 | 3588, 2742 |
| 21:38 | 15220 | al hijo, | 3588, 8207 | 3588, 5207 |
| 22:34 | 16032 | se juntaron | 5863 | 4863 |
| 23:26 | 16754 | lo \add que está\add* de fuera | 3588, 16622 | 3588, 1622 |
| 23:34 | 16916 | escribas; | 0.1122 (decimal) | 1122 |
| 24:24 | 17479 | darán | 0.02 (decimal) | ? (1325?) |
| 25:24 | 18472 | también | 25302 | 2532 |
| 25:25 | 18515 | lo \add que es\add* tuyo. | 53588, 4674 | 3588, 4674 |
| 25:35 | 18715 | tuve hambre, | 9383 | 3983 |

## Untagged words (not `\add`, not `¶`)

| Ref | Rows | WPL | Note |
|---|---|---|---|
| 1:11 | 182–186 | [a Joacim; y Joacim engendró] | Bracketed text not in the Greek — leave untagged |
| 1:19 | 335 | como | Probably an oversight |
| 5:38 | 2532–2534 | a los antiguos: | Probably an oversight |
| 25:42 | 18869 | me | Probably an oversight |

## Likely wrong (valid) numbers

| Ref | WPL | Value | Likely |
|---|---|---|---|
| 6:25 | no (¿La vida no es más…?) | 5590 (copied from "vida") | 3780 |

More may surface while settling the conventions — see `CONVENTIONS.md` §12.

## Other observations

- 82 rows contain `\add` and also carry Strong's numbers (e.g. `para invalidar\add los\add*` → 2647). These need nested markup: `\w para invalidar\+add los\+add*|strong="G2647"\w*`.
- `\add` count: 307 in spreadsheet vs 306 in repo (the 5:1 difference above).
- The repo has no `\wj` yet; the WJ column would add it (≈9,250 word rows).

## Proposed USFM 3 conversion rules

- One `\w …|strong="G####"\w*` per WPL row; multiple numbers as `strong="G3588,G935"`.
- Leading `¿ ¡ ( [` and trailing `. , ; : ? ! ) ]` stay outside `\w`.
- Inside `\wj … \wj*` use `\+w … \+w*`; close `\wj*` before each `\v`.
- `\add` inside a tagged phrase becomes `\+add`; untagged `\add`, `¶` and brackets stay as plain text.
- Validate by stripping tags and diffing each verse against the current file; then run through u2o.

## Decisions (Vince, 2026-12-29)

1. The words of Jesus are marked: `\wj` comes from the WJ column when the tagged USFM is made.
   The color is a display setting that each reader can turn on or off.
2. Corrections are made in the spreadsheet, from the reviewed list.
3. 2 Juan stays with Mateo as the second test book.

## Phrases kept whole (decided by Vince, 2026-12-29)

One Greek word wraps around another, or the phrase is a single name in Greek:

| Ref | Phrase | Numbers | Why |
|---|---|---|---|
| 14:13 | cuando el pueblo \add lo\add* oyó, | 191, 3588, 3793 | `cuando … oyó` is one Greek word, with `el pueblo` inside it |
| 14:14 | los que de ellos había enfermos. | 3588, 732, 846 | same, around `de ellos` |
| 20:24 | como los diez oyeron | 191, 3588, 1176 | same, around `los diez` |
| 24:46 | cuando su Señor viniere, | 2064, 3588, 2962, 846 | same, around `su Señor` |
| 22:16 | los de Herodes, | 3588, 2265 | one Greek word (Herodians) plus its article; `los` could be either |
