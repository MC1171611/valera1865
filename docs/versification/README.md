# Verse numbering: Reina-Valera 1865 and the KJV

In ten books the 1865 printing numbers some verses differently from the King James Version.
This table lists every such verse, so the two texts can be lined up verse by verse, for example
in a printed parallel Bible. Every other verse has the same number in both.

The same data is in [`rv1865-kjv.json`](rv1865-kjv.json): for each book code, a KJV verse
(`"chapter:verse"`) and the list of 1865 verses that hold its text. A KJV verse that the 1865
printing splits in two lists two verses; two KJV verses that it joins list the same verse.

## How it was made

- **From `\va` tags.** Where the USFM marks the 1865 printing's own number with `\va`
  (Judges 14, 1 Kings 22, 2 Chronicles 16, Ezekiel 1, Hosea 13–14, Jonah 1–2).
- **By comparing the texts.** Where a chapter has a different number of verses with no `\va`
  tag, the verses were read side by side to find where the 1865 printing joins or splits one
  (1 Samuel 20, 1 Chronicles 3, 2 Chronicles 33, Psalm 13, Jeremiah 39). If a `\va` tag is
  added to the USFM for these later, the table can be rebuilt from the tags alone.

Made with `Tools/usfm2json.py` in the Sermon Notes app (MC1171611/sermonfolder), which uses the
map to look up passages typed with either numbering and to show the KJV and the Valera side by side.

| KJV | Reina-Valera 1865 | How |
|---|---|---|
| Judges 14:18 | Jueces 14:18, 14:19 | `\va` |
| Judges 14:19 | Jueces 14:20 | `\va` |
| Judges 14:20 | Jueces 14:21 | `\va` |
| 1 Samuel 20:42 | 1 Samuel 20:42, 20:43 | compared |
| 1 Kings 22:43 | 1 Reyes 22:43, 22:44 | `\va` |
| 1 Kings 22:44 | 1 Reyes 22:45 | `\va` |
| 1 Kings 22:45 | 1 Reyes 22:46 | `\va` |
| 1 Kings 22:46 | 1 Reyes 22:47 | `\va` |
| 1 Kings 22:47 | 1 Reyes 22:48 | `\va` |
| 1 Kings 22:48 | 1 Reyes 22:49 | `\va` |
| 1 Kings 22:49 | 1 Reyes 22:50 | `\va` |
| 1 Kings 22:50 | 1 Reyes 22:51 | `\va` |
| 1 Kings 22:51 | 1 Reyes 22:52 | `\va` |
| 1 Kings 22:52 | 1 Reyes 22:53 | `\va` |
| 1 Kings 22:53 | 1 Reyes 22:54 | `\va` |
| 1 Chronicles 3:23 | 1 Crónicas 3:22 | compared |
| 1 Chronicles 3:24 | 1 Crónicas 3:23 | compared |
| 2 Chronicles 16:14 | 2 Crónicas 16:14, 16:15 | compared |
| 2 Chronicles 33:11 | 2 Crónicas 33:10 | compared |
| 2 Chronicles 33:12 | 2 Crónicas 33:11 | compared |
| 2 Chronicles 33:13 | 2 Crónicas 33:12 | compared |
| 2 Chronicles 33:14 | 2 Crónicas 33:13 | compared |
| 2 Chronicles 33:15 | 2 Crónicas 33:14 | compared |
| 2 Chronicles 33:16 | 2 Crónicas 33:15 | compared |
| 2 Chronicles 33:17 | 2 Crónicas 33:16 | compared |
| 2 Chronicles 33:18 | 2 Crónicas 33:17 | compared |
| 2 Chronicles 33:19 | 2 Crónicas 33:18 | compared |
| 2 Chronicles 33:20 | 2 Crónicas 33:19 | compared |
| 2 Chronicles 33:21 | 2 Crónicas 33:20 | compared |
| 2 Chronicles 33:22 | 2 Crónicas 33:21 | compared |
| 2 Chronicles 33:23 | 2 Crónicas 33:22 | compared |
| 2 Chronicles 33:24 | 2 Crónicas 33:23 | compared |
| 2 Chronicles 33:25 | 2 Crónicas 33:24 | compared |
| Psalms 13:6 | Salmos 13:5 | compared |
| Jeremiah 39:18 | Jeremías 39:17 | compared |
| Ezekiel 1:28 | Ezequiel 1:28, 1:29 | `\va` |
| Hosea 13:16 | Oseas 14:1 | `\va` |
| Hosea 14:1 | Oseas 14:2 | `\va` |
| Hosea 14:2 | Oseas 14:3 | `\va` |
| Hosea 14:3 | Oseas 14:4 | `\va` |
| Hosea 14:4 | Oseas 14:5 | `\va` |
| Hosea 14:5 | Oseas 14:6 | `\va` |
| Hosea 14:6 | Oseas 14:7 | `\va` |
| Hosea 14:7 | Oseas 14:8 | `\va` |
| Hosea 14:8 | Oseas 14:9 | `\va` |
| Hosea 14:9 | Oseas 14:10 | `\va` |
| Jonah 1:17 | Jonás 2:1 | `\va` |
| Jonah 2:1 | Jonás 2:2 | `\va` |
| Jonah 2:2 | Jonás 2:3 | `\va` |
| Jonah 2:3 | Jonás 2:4 | `\va` |
| Jonah 2:4 | Jonás 2:5 | `\va` |
| Jonah 2:5 | Jonás 2:6 | `\va` |
| Jonah 2:6 | Jonás 2:7 | `\va` |
| Jonah 2:7 | Jonás 2:8 | `\va` |
| Jonah 2:8 | Jonás 2:9 | `\va` |
| Jonah 2:9 | Jonás 2:10 | `\va` |
| Jonah 2:10 | Jonás 2:11 | `\va` |
