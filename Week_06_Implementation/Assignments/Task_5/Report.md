# Task 5 – Report z testov: riešenie úloh cez RAG pipeline

Written for: course instructor reviewing Task 5.

**Postup:** skript `solve_tasks.py` pre každú z 10 úloh z `missing_code.json` vyhľadá 5 najrelevantnejších chunkov (Task 4, bez stubu samotnej metódy), pošle jeden prompt modelu `gpt-5-mini` a vloží vrátenú metódu do cieľového súboru namiesto stubu. Výsledok sa pred zápisom overí cez `ast`, takže sa zapíše len kód, ktorý sa dá sparsovať.

**Výsledky behu:**
- Všetkých 10 metód bolo zapísaných (log v `run_log.jsonl`).
- Unit testy pred riešením: 481 testov, 35 zlyhaní, 17 chýb.
- Unit testy po riešení: 481 testov, 1 zlyhanie, 22 chýb.

**Analýza:** počet problémov klesol, ale 22 chýb pribudlo. Vygenerovaný kód je syntakticky správny, no používa atribúty, ktoré v repozitári neexistujú:
- `BulkDiscountPricing` odkazuje na `self.base`, skutočný atribút má iný názov (10 chýb v `test_pricing.py`).
- `Order` odkazuje na `self._lines`, ktorý neexistuje (7 chýb v `test_orders.py`).
- Niektoré prechody `OrderStateMachine` sú nesprávne (5 chýb).

Príčina je pravdepodobne v kontexte: model nedostal definície atribútov z `__init__`, takže ich odhadol.

**Záver:** pipeline funguje technicky (volanie API, výber kontextu, bezpečný zápis), ale kvalita generovaného kódu je nedostatočná. Ďalší krok by bol vždy pridať do promptu `__init__` a atribúty cieľovej triedy a spúšťať testy po každej metóde zvlášť. Zmeny sú zatiaľ len v pracovnej kópii `AI4SE_Playground` a nie sú commitnuté.
