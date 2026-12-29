# Strong's tagging conventions — Valera 1865 (draft)

Drafted 2026-12-02 from the hand-tagged Mateo word list (`RV1865.wpl.xlsx`, sheet `MAT`, 16,301 tagged rows).
These are the conventions the Mateo file actually follows, with counts as evidence. Section 12 lists the
places where Mateo is inconsistent and a choice is needed before other books are tagged.

Status: **draft for review**. Nothing here is final until marked as decided.

Decided so far: dictionary (lemma) numbers, not form numbers (section 12, item 1); names and 3588 follow the
Greek (item 3); numbers on supplied words (item 5). All Vince, 2026-12-29. Still open: the article (item 2).

---

## 1. The unit of tagging: one row = one Greek correspondence

Each WPL row is the Spanish word or phrase that renders one Greek word (or a tight group of Greek words).

- 75% of rows are a single Spanish word; 19% are two words; a few run to 8 (idioms).
- Spanish words that have **no Greek counterpart** are not given a row of their own. They join the row of
  the word they belong with:
  - `de la generación` → 1078 (Greek βίβλος γενέσεως has no article and no preposition)
  - `de David,` → 1138 · `de Babilonia;` → 897
  - `se halló` → 2147 · `he venido` → 2064 · `había entendido` → 198
- If the Spanish word renders something in the Greek, it gets its own row or its own number (see the article
  rules below).

## 2. Several numbers on one row

- Up to 4 numbers per row (Mateo: 1 → 13,569 rows; 2 → 2,023; 3 → 343; 4 → 36).
- **Numbers are listed in Greek word order**, not Spanish order:
  - `a su pueblo` → 3588, 2992, 846 (τὸν λαὸν αὐτοῦ)
  - `el Señor` → 5259, 3588, 2962 (ὑπὸ τοῦ κυρίου)
  - `Juan` → 846, 3588, 2491 (αὐτὸς ὁ Ἰωάννης)
- Use several numbers when the Spanish cannot be split without breaking a word or an idiom:
  - `conviene` → 4241, 1510 (πρέπον ἐστίν)
  - `haber concebido` → 1722, 1064, 2192 (ἐν γαστρὶ ἔχουσα)
  - `que interpretado quiere decir:` → 3739, 1510, 3177

## 3. The Greek article (3588)

The rule is driven by the **Greek**, not the Spanish:

- **Greek has an article → 3588 is tagged**, whether or not Spanish shows it:
  - `Jesús` → 3588, 2424 (141 times; ὁ Ἰησοῦς) · `pecados.` → 3588, 266
- **Spanish has an article but the Greek doesn't → no 3588**; the article joins the noun's row:
  - `el ángel` → 32 · `la ciudad` → 4172 · `los Gentiles,` → 1484
- A Spanish preposition that renders a Greek **article in the genitive or dative** gets 3588:
  - `de` → 3588 (69 rows) · `a` → 3588 (111 rows) · `por` → 3588 (6:25 "por vuestra vida", τῇ ψυχῇ)
- A substantival or relative article is tagged 3588 alone:
  - `lo que` → 3588 · `los que` → 3588 · `el cual` → 3588 · `al que` → 3588
- A supplied word that renders an article gets 3588: `\add hijo\add*` → 3588 (4:21, τὸν τοῦ Ζεβεδαίου).

## 4. Prepositions

Tagged by the Greek preposition they render; when Greek has a bare case with no preposition, the Spanish
preposition joins the noun's row.

| Spanish | Usual Greek | Mateo counts |
|---|---|---|
| de | 575 / 1537 / 4012 / 5259 | 63 / 43 / 10 / 9 (plus 69 × 3588) |
| a | 1519 / 4314 / 1909 | 75 / 28 / 13 (plus 111 × 3588) |
| en | 1722 / 1519 / 1909 | 212 / 83 / 35 |
| por | 1223 / 1722 / 1519 / 5259 | 32 / 30 / 14 / 12 |
| con | 3326 / 1722 | 47 / 13 |

Fixed phrases stay together: `en pos de` → 3694 · `al rededor de` → 4012 · `por causa de` → 1752.

## 5. Pronouns and possessives

- Third person (`le`, `les`, `lo`, `la`, `su`, `sus`, `él`, `los`) → **846** in the large majority
  (`le` 154/159, `su` 106/111, `sus` 65/68).
- Enclitic pronouns stay on the verb row, with 846 added when the Greek has it:
  `dejarla` → 630, 846 · `a adorarle.` → 4352, 846.
- First and second person → the dictionary number: **1473** (ἐγώ: yo, me, mí, mi, nos, nosotros, nuestro) and
  **4771** (σύ: tú, te, ti, tu, os, vosotros, vuestro).

## 6. Verbs

- One row per Greek verb, including Spanish auxiliaries and reflexive `se`:
  `he venido` → 2064 · `se cumpliese` → 4137 · `habéis de comer,` → 5315.
- Every form of εἰμί (`es`, `son`, `era`, `será`, `sea`…) → the dictionary number **1510**.

## 7. Conjunctions and particles

| Spanish | Greek | Mateo counts |
|---|---|---|
| y / e | 2532 / 1161 | 1,093 / 296 |
| mas | 1161 / 235 | 125 / 13 |
| porque | 1063 / 3754 | 110 / 44 |
| que | 3754 / 3739 / 2443 / 1063 | 78 / 22 / 16 / 14 |
| entonces | 5119 (τότε); 2532 or 1161 when it renders καί / δέ | 87 / 21 / 16 |
| he aquí | 2400 | 58 |
| sino | 235; `1487, 3361` for εἰ μή | 17 / 15 |

## 8. Negation

- `no` → 3756 (οὐ) or 3361 (μή); `no` → 3756, 3361 for the emphatic οὐ μή (11 rows).
- When a Greek negative word carries a verb's meaning, the whole phrase is one row:
  `no halló nada` → 3762, 2147 · `¿No respondes nada?` → 3762, 611.

## 9. Proper names and titles

- Tagged with the name's number, plus 3588 when the Greek has the article (see section 3).
- `Jesu Cristo` is split: `de Jesu` → 2424, `Cristo,` → 5547.
- `\sc Jesús\sc*` and `\sc Cristo\sc*` are tagged like the plain words.

## 10. Supplied words (`\add`)

- `\add` words with no Greek behind them are **untagged** (225 rows).
- `\add` words that render something implicit in the Greek verb or case **stay on that word's row**
  (82 rows): `para invalidar\add los\add*` → 2647 · `oyéndo\add lo\add*` → 191 ·
  `de \add agua\add* fría` → 5593.

## 11. Marks and punctuation

- `¶` gets its own untagged row (95 rows).
- Punctuation stays attached to the word in the spreadsheet (`Cristo,`); conversion moves it outside `\w`.
- Leading `¿` (171), `¡` (27), `(` and `[` stay attached the same way.
- Bracketed text not found in the Greek (1:11 `[a Joacim; y Joacim engendró]`) is untagged.
- **WJ column**: `TRUE` on every row spoken by Jesus; speech introductions (`dijo:`) are not marked.

---

## 12. Inconsistencies to decide before tagging other books

1. **DECIDED 2026-12-29 (Vince): dictionary (lemma) numbers, not form numbers.**
   Strong's has separate numbers for many inflected forms, and Mateo mixed both systems. The form numbers in
   the spreadsheet were converted (806 cells in `MAT`; `2JN` had none):

   | Dictionary number | Form numbers it replaces | Cells changed |
   |---|---|---|
   | 1473 ἐγώ | 1691, 1698, 1700, 2248, 2249, 2254, 2257, 3165, 3427, 3450 | 191 |
   | 4771 σύ | 4571, 4671, 4675, 5209, 5210, 5213, 5216 | 342 |
   | 1510 εἰμί | 1488, 1498, 1511, 1526, 2070, 2071, 2075, 2076, 2077, 2252, 2258, 2277, 2468, 5600, 5607 | 214 |
   | 3778 οὗτος | 5023, 5024, 5025, 5026, 5124–5130 | 59 |

   Not converted, because Strong's gives them entries of their own rather than calling them a case or person of
   another word: 2036 (εἶπον), 4483 and 2046 (said), 1492 (saw), 2400 and 2396 (he aquí), 5315 (ate), 4119 and 4118 (more, most).
   Robinson's tagged text files several of these under 3004, 3708 and 4183. Vince confirmed on 2026-12-29 that
   Strong's own entries are kept.

2. **Article on its own row or joined to the noun.** Both occur for the same construction:
   `la` (3588) + `nave` (4143) on two rows, but `la transmigración` → 3588, 3350 on one row
   (`el/la/los/las` alone as 3588: 482 rows; article joined to its noun with 3588 plus the noun's number:
   535 rows).
   Suggestion: give the article its own row whenever the Spanish article directly renders the Greek article,
   and join only when something comes between them (`su padre,` → 3588, 3962).

3. **DECIDED 2026-12-29: names follow the Greek.** 3588 when the Greek has the article, none when it doesn't.
   Mateo was checked against the Greek; the 7 names that lacked it were corrected.

4. **SETTLED 2026-12-29: repeated numbers.** When one Greek word is split over two Spanish rows, both rows carry its
   number (`recibirán` | `por heredad.` → 2816). The copy errors found in Mateo (6:25, 24:21 and others) were corrected.

5. **DECIDED 2026-12-29: supplied words.** An `\add` word keeps a number when a Greek word stands behind it
   (`\add hijo\add*` → 3588, nine such rows in Mateo); otherwise it stays untagged.

See `MAT-wpl-issues.md` for invalid numbers and text differences.
