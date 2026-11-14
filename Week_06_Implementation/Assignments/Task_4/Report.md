# Task 4 – Párovanie embeddingov s úlohou: návrhové rozhodnutia

## Metóda

Úloha sa embeduje rovnakým `embedder.joblib` ako chunky z Task 3. Podobnosť sa počíta brute-force kosínusovou podobnosťou (skalárny súčin normalizovaných vektorov, `numpy`). Vracia sa top *n* chunkov, predvolene 5. Pri 742 chunkoch to trvá milisekundy a nie je potrebný približný index.

**Prečo nie threshold ani bonus za kľúčové slová:** pevný počet výsledkov je jednoduchý a predvídateľný. Prah by závisel od dotazu, bonus za identifikátory by pridal váhu bez overenia.

## Overenie

Režim `--eval` použije ako dotaz docstring každej z 10 metód v `missing_code.json` a meria, či sa správna metóda objaví v top 5 a top 10.

**Výsledky:**

- recall@5 = 0,20 (2 z 10)
- recall@10 = 0,30 (3 z 10)

Metóda nájde správny chunk len zriedka. Dôvody, ktoré vidím:

- Docstringy sú krátke a všeobecné (napr. „Return the number of line items.“). Obsahujú málo slov, ktoré by sa zhodovali s kódom.
- TF-IDF slovník je len z kódu repozitára. Slová, ktoré v kóde nie sú, sa ignorujú.
- Vzorka je malá (10 dotazov), takže čísla sú hrubý odhad.

**Obmedzenia a ďalší krok:** pri takto nízkom recall by bolo vhodné porovnať variantu s bonusom za identifikátory (C) alebo použiť neurónový embedding z Task 3 ako alternatívu. Výsledky by sa mali porovnať na tom istom evaluačnom súbore.
