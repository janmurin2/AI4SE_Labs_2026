# Task 9 – konfigurácia Claude Code

Claude Code nemá jeden konfiguračný súbor – nastavenia sú rozdelené do viacerých súborov v repozitári a v `~/.claude/`:

| Task | Súbor |
|---|---|
| 1 – system prompt | [CLAUDE.md](../../../CLAUDE.md) |
| 2 – slash command | [.claude/commands/report.md](../../../.claude/commands/report.md) |
| 3 – AGENTS.md | [AGENTS.md](../../../AGENTS.md), [Week_04_Requirements/AGENTS.md](../../../Week_04_Requirements/AGENTS.md), [Week_06_Implementation/AGENTS.md](../../../Week_06_Implementation/AGENTS.md) (+ `CLAUDE.md` s importom `@AGENTS.md`) |
| 4 – profil | [.claude/agents/lab-tutor.md](../../../.claude/agents/lab-tutor.md) |
| 5 – skill | [.claude/skills/explain-code/SKILL.md](../../../.claude/skills/explain-code/SKILL.md) |
| 6 – subagenti | bez konfigurácie (vstavaná funkcia) |
| 7 – MCP server | [.mcp.json](../../../.mcp.json) |
| 8 – pravidlo | [.claude/rules/plan-before-editing.md](../../../.claude/rules/plan-before-editing.md) |
| všeobecné | [.claude/settings.local.json](../../../.claude/settings.local.json) (povolenia projektu), `~/.claude/settings.json` (model, effort, téma) |

**Neodovzdané (citlivé údaje):** `~/.claude/.credentials.json` (prihlasovacie tokeny), `~/.claude.json` (údaje o účte), `~/.claude/history.jsonl` (história promptov) a súbory `.env` (API kľúče). Ostatné súbory žiadne kľúče neobsahujú.
