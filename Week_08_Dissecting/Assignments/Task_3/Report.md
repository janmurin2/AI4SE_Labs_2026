# Task 3 – AGENTS.md

Claude Code natívne používa vlastný súbor **CLAUDE.md**, ktorý vytvára vstavaný príkaz `/init` (alebo ho stačí vypýtať v bežnom prompte). AGENTS.md sám nenačítava, preto ho CLAUDE.md importuje riadkom `@AGENTS.md`.

**Postup (bežnými promptami, bez `/init`):**
1. Prompt na vytvorenie projektového CLAUDE.md podľa obsahu repozitára (Task 1), potom iterácia „skráť ho“ a doplnenie pravidla len read-only git operácií.
2. Prompt „vytvor AGENTS.md“ – všeobecný obsah sa presunul do koreňového [AGENTS.md](../../../AGENTS.md), v CLAUDE.md ostal import `@AGENTS.md` a git pravidlo.
3. Pribudli AGENTS.md pre týždne s kódom: [Week_04_Requirements](../../../Week_04_Requirements/AGENTS.md) a [Week_06_Implementation](../../../Week_06_Implementation/AGENTS.md), každý s CLAUDE.md obsahujúcim `@AGENTS.md`.
