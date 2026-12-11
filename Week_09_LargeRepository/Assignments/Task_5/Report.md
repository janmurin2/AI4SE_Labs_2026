# Task 5 – Hodnotenie odpovedí

## Výsledky


| Otázka                   | T1 basic | T2 rude  | T3 AGENTS.md | T4 AGENTS.md+grep |
| ------------------------- | -------- | -------- | ------------ | ----------------- |
| Q1 RuneProvider null      | 8        | 8        | 9            | 8                 |
| Q2 feature per aplikácia | 6        | 5        | 9            | 4                 |
| Q3 CSS konzoly            | 7        | 8        | 9            | 8                 |
| Q4 createSchema           | 10       | 10       | 9            | 10                |
| **Priemer**               | **7.75** | **7.75** | **9.0**      | **7.5**           |
| Tokeny                    | 242k     | 361k     | 335k         | 264k              |
| Tool calls                | 39       | 17       | 79           | 32                |
| Čas (súčet, s)         | 157      | 111      | 231          | 157               |

## Ktorý setup bol najlepší

Najlepšie dopadol **T3 (hierarchické AGENTS.md)**. Dôvody:

- AGENTS.md pri moduloch poslali agenta rovno do správneho modulu, napr. willow-ledger alebo dragon-rider-web. Slovník mu pomohol nájsť aj menej zrejmé riešenia, napr. že Ledger je JDBC a Doctrine je stratégia.
- Agent sa pozrel aj na širší kontext. Pri Q2 ako jediný ponúkol celú stratégiu cez `RevolvingDoctrine`, skoro rovnakú ako referencia. Pri Q3 pokryl obe konzoly aj rebuild modulu.
- Najväčší rozdiel je pri Q2. Pri Q1 a Q4 odpovedali všetky setupy podobne dobre.

Cena: T3 bol najdrahší. Oproti T1 minul o 38 % viac tokenov a 2× viac tool calls, lebo agent najprv čítal celý reťazec AGENTS.md.

## Ostatné setupy

- **T1 basic** – Dobrý pomer ceny a kvality. Príčiny našiel správne, ale pri Q2 radil niečo iné ako referencia.
- **T2 rude** – Hrubý prompt spravil odpovede konkrétnejšie, napr. pri Q3 našiel presné CSS pravidlo. Správnejšie však neboli a pri Q2 sa od referencie skôr vzdialil. Viac tokenov je kvôli prenesenému kontextu.
- **T4 grep** – Lacný a rýchly, ale nájde len to, čo zachytia grep vzory. Pri Q2 stratégiu vôbec nespomenul, preto má najnižší priemer.

## Obmedzenia

- Referenčné odpovede sú krátke odpovede zo Stack Overflow a nie vždy sú najlepšie. Napr. Q1 popisuje príčinu nepresne a Q3 ponúka len fork. Preto som hodnotil zhodu s referenciou aj to, či je odpoveď vecne správna.
- Hodnotil som len ja a len 4 otázky, takže rozdiel 0.25 bodu nič neznamená. Jasný je len náskok T3.
