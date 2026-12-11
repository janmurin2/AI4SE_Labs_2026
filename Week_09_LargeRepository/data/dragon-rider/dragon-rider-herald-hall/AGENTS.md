# AGENTS.md – `dragon-rider-herald-hall`

Read the parent [AGENTS.md](../AGENTS.md) first; its rules apply here. Each subfolder has its own `AGENTS.md` with a file-by-file listing.

## Purpose

Command-line console (CLI) to administer features of a DragonRider instance, with ANSI-coloured output.

## Key code

- `MainHeraldHall` – `main` entry point; `DragonRiderHeraldHallProcessor` – command processing; `DragonRiderHeraldHallOptions` (commons-cli), `DragonRiderHeraldHallDisplay`.
- `heraldhall.ansi` – ANSI colours/terminal (jansi); `heraldhall.util` – OS detection.

## Dependencies

- Internal: `dragon-rider-rune-ward`, `dragon-rider-store-rune-coffer`
- External (non-test): `commons-cli`, `commons-lang`, `jansi`, `jcl-over-slf4j`, `logback-classic`
- Used by: no other module

## Build & test

- From the repository root: `mvn -pl dragon-rider-herald-hall -am test` (`-am` also builds the modules it depends on).
- `target/` is build output – never edit it or read it as source.

## Pitfalls

- Depends on `dragon-rider-rune-ward` and `dragon-rider-store-rune-coffer`, so build them first (`-am`).

## Subfolders

- [`src/`](src/AGENTS.md)
