# Task 2 – Chunking repozitára: návrhové rozhodnutia

## Čo sa chunkuje
 Všetkých 27 `.py` súborov v `AI4SE_Playground` (balík aj testy), spolu 742 chunkov v `chunks.jsonl`.

## Metóda
 Delenie podľa štruktúry kódu cez modul `ast`. Každá funkcia a metóda je samostatný chunk, trieda má chunk pre hlavičku, modulový kód sa zoskupuje do blokov. Každá metóda nesie hlavičku a docstring svojej triedy ako kontext.

## Veľkosť
Strop 80 riadkov s prekrytím 10 riadkov pre dlhšie funkcie. Strop sa nepoužil, najdlhší chunk má 55 riadkov.

## Formát
JSON Lines, jeden chunk na riadok, s číslami riadkov, názvom a textom. Čitateľný, nezávislý od jazyka a pripravený na vektorový index.

## Obmedzenia
Funguje len pre Python, komentáre mimo funkcií a tried sa nezachytia, veľkosť sa meria v riadkoch a nie v tokenoch.
