# Task 1 – úprava system promptu

Používam **Claude Code** (rozšírenie pre VS Code). Jeho vstavaný system prompt je súčasťou programu a nedá sa priamo upraviť ako súbor. Claude Code však ponúka tieto spôsoby, ako ho doplniť alebo zmeniť:

- **CLAUDE.md** – text, ktorý sa posiela s každým promptom (globálne `~/.claude/CLAUDE.md`, alebo pre projekt v koreni repozitára).
- **Output styles** – vlastný štýl v `~/.claude/output-styles/`, ktorý priamo mení system prompt (`/output-style`).
- **CLI prepínače** – `--append-system-prompt` (doplní) a `--system-prompt-file` (nahradí celý prompt).

**Moja úprava:** vytvoril som nový projektový [CLAUDE.md](../../../CLAUDE.md) s popisom repozitára, konvenciami (reporty po slovensky) a pravidlom, že agent smie robiť iba read-only git operácie.
