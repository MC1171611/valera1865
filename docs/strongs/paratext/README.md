# Strong's-tagged books for Paratext

Generated files. Don't edit them: change the words in `USFM/` (through Paratext) or the numbers in
`../RV1865.wpl.xlsx`, then run `python3 docs/strongs/to_usfm.py`.

- `41MATESrv1865-strongs.SFM`: Mateo, 17,396 tagged words or phrases, words of Jesus in `\wj`.
- `642JNESrv1865-strongs.SFM`: 2 Juan, 231 tagged words or phrases.

They are for a **separate** Paratext project, not the main one, and the websites don't read this folder.
The script stops without writing a book if removing the tags doesn't give back the file in `USFM/` byte for byte.

## Markup

- `\w texto|strong="G2424"\w*`; several numbers: `strong="G3588,G2424"`, in Greek word order.
- Punctuation stays outside `\w`.
- Words of Jesus: `\wj … \wj*`, closed inside each verse; markers inside take a plus sign (`\+w`, `\+add`).
- `\add` and `\sc` inside a tagged phrase become `\+add` and `\+sc`.

## Checked 2026-12-30

Both files parse with no errors and no leftover attributes in `sil-machine` (SIL's USFM parser, with its standard
`usfm.sty`) and in `usfmtc`. Every `\w` keeps its number, and `sil-machine` writes the file back identically.
Not tested in Paratext itself.
