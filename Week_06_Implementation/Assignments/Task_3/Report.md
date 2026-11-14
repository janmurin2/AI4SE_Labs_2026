# Task 3 – Embedding chunkov: návrhové rozhodnutia

## Metóda

TF-IDF nad kódovo orientovanými tokenmi, potom LSA (`TruncatedSVD`) na 256 dimenzií a L2 normalizácia. Výsledkom sú husté vektory, takže podobnosť je skalárny súčin.

## Čo sa embedduje

Hlavička chunku (súbor | trieda.metóda | docstring) a jeho kód. Hlavička pomáha spojiť prirodzený jazyk úlohy s miestom v kóde.

## Tokenizácia

Identifikátory sa rozdelia na slová podľa `_` a veľkých písmen (`stock_report` → `stock`, `report`; `getSkuCount` → `get`, `sku`, `count`). Celý identifikátor sa zachová ako samostatný token. Odstránia sa anglické stop slová a kľúčové slová Pythonu (`def`, `self`, `return`…). Termy vyskytujúce sa v menej ako dvoch chunkoch sa zahodia.

## Úložisko

- `chunk_embeddings.npz`: polia `ids` a `vectors` (742 × 256, float32), zarovnané po riadkoch.
- `embedder.joblib`: natrénovaný pipeline. Potrebný na embedovanie úloh v Task 4 rovnakým spôsobom ako chunky.

## Prečo LSA

Dáva husté vektory požadovanej veľkosti a deterministicky (`random_state=0`). Vysvetlený rozptyl je 0,931.

## Overenie

Vektory sú normalizované. Testovací dotaz „compute the stock quantity of each sku in the warehouse“ vracia najprv chunky z `inventory.py` a `test_inventory.py`, čo zodpovedá zámeru.

## Obmedzenia

Kvalita je nižšia ako pri neurónových modeloch, nerozumie synonymám a je viazaná na slovník tohto repozitára. Pri väčšom korpuse by bolo vhodné pridať retrieval s BM25.
