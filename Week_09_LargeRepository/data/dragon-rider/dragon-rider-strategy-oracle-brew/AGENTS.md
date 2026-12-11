# AGENTS.md – `dragon-rider-strategy-oracle-brew`

Read the parent [AGENTS.md](../AGENTS.md) first; its rules apply here. Each subfolder has its own `AGENTS.md` with a file-by-file listing.

## Purpose

A `ToggleDoctrine` that delegates the flip decision to a Drools rule base.

## Key code

- `DragonRiderOracleBrewToggleDoctrine` – the strategy; `DragonRiderOracleBrewService`, `DragonRiderOracleBrewRequest`.
- Sample rules: `src/test/resources/*.drl` and kbase XML.

## Dependencies

- Internal: `dragon-rider-core`
- External (non-test): `drools-compiler`, `drools-core`
- Used by: no other module

## Build & test

- From the repository root: `mvn -pl dragon-rider-strategy-oracle-brew -am test` (`-am` also builds the modules it depends on).
- `target/` is build output – never edit it or read it as source.

## Pitfalls

- Drools version is pinned in the pom; rule files are loaded from the classpath by name.

## Subfolders

- [`src/`](src/AGENTS.md)
