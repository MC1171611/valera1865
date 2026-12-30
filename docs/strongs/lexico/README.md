# Léxico griego de la Valera 1865 (borrador)

Entradas propias en castellano para los números de Strong, hechas a partir de cómo la 1865 traduce cada palabra griega.
Nada de esto se publica: solo se publicaría un lote revisado (`_revisado.csv`), y los números siguen ocultos a los lectores.

- `lexico_griego_1.csv`: lote 1, las 100 palabras de contenido más frecuentes de Mateo (sin artículos, pronombres, partículas, *ser*, numerales ni nombres propios). Falta la revisión de Vince.
- Traducciones y recuentos: `../RV1865.wpl.xlsx`, hoja `MAT`, agrupados bajo los lemas ya revisados de `concordancia-rv1865`. Las 4 filas con número dudoso (Mat 5:25, 13:24, 19:9, 22:3) se cuentan como si estuvieran corregidas.
- Definiciones: escritas a partir de los versículos; el sentido se compara con Strong 1890 (dominio público, XML CC0 `morphgnt/strongs-dictionary-xml`). No se copia el Strong en español.
- `scripts/`: `entries.py` tiene el texto de las entradas; `build.py` comprueba que cada cita está en el USFM y que el versículo lleva ese número; `lemchk.py` compara con los lemas de la concordancia; `xlsx.py` hace la hoja de revisión. Las rutas suponen los repos en `/home/claude/` y se ejecutan desde una carpeta de trabajo: `sel.py`, `build.py`, `xlsx.py`.
- Texto griego de control: Robinson, Textus Receptus (`byztxt/greektext-textus-receptus`, dominio público).
