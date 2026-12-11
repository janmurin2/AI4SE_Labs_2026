# AGENTS.md – `dragon-rider-store-guild-charter`

Read the parent [AGENTS.md](../AGENTS.md) first; its rules apply here. Each subfolder has its own `AGENTS.md` with a file-by-file listing.

## Purpose

Storage adapter: implements DragonRider's store interfaces (`RelicVault` for features, `PropertyStore`, and where present `EventRepository` for audit) on top of **Apache Commons Configuration (adapter both ways)**.

## Key code

- Main types: `PropertyStoreGuildCharter`, `DragonCharter`.
- Tests extend the shared contract tests from `dragon-rider-test` (`RelicVaultTestSupport`, `PropertyStoreTestSupport`, `EventRepositoryTestSupport`); a new store implementation must pass them unchanged.

## Dependencies

- Internal: `dragon-rider-core`, `dragon-rider-test` (test)
- External (non-test): `commons-configuration`
- Used by: `dragon-rider-store-ember-ledger`

## Build & test

- From the repository root: `mvn -pl dragon-rider-store-guild-charter -am test` (`-am` also builds the modules it depends on).
- `target/` is build output – never edit it or read it as source.

## Pitfalls

- Java package is `org.dragonrider.commonsconf`.

## Subfolders

- [`src/`](src/AGENTS.md)
