# Task 4 – profil / režim

Claude Code nemá profily prepínateľné cez dropdown. Najbližšou alternatívou sú **custom agenti** (subagenti) v `.claude/agents/<nazov>.md`, ktorí majú vlastný system prompt, model a povolené nástroje. Teplotu (temperature) Claude Code nastaviť neumožňuje.

Ďalšie podobné možnosti:
- **Output styles** (`/output-style`) – prepínanie system promptu hlavnej session.
- **Permission modes** (default / accept edits / plan) – prepínač priamo vo VS Code.

**Vytvorený profil:** agent [lab-tutor](../../../.claude/agents/lab-tutor.md) – model `sonnet`, nástroje iba na čítanie (`Read, Glob, Grep`), system prompt: vysvetľovať postup riešenia úloh po slovensky bez úprav súborov. Použitie: „use lab-tutor to explain task 5“, alebo celá session cez `claude --agent lab-tutor`.
