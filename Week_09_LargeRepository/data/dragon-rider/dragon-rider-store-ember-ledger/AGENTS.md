# AGENTS.md – `dragon-rider-store-ember-ledger`

Read the parent [AGENTS.md](../AGENTS.md) first; its rules apply here. Each subfolder has its own `AGENTS.md` with a file-by-file listing.

## Purpose

Storage adapter: implements DragonRider's store interfaces (`RelicVault` for features, `PropertyStore`, and where present `EventRepository` for audit) on top of **Netflix Archaius (exposes the property store as an Archaius configuration source)**.

## Key code

- Main types: `PropertyStoreEmberLedger`, `DragonRiderPolledConfigurationSource`.
- Tests extend the shared contract tests from `dragon-rider-test` (`RelicVaultTestSupport`, `PropertyStoreTestSupport`, `EventRepositoryTestSupport`); a new store implementation must pass them unchanged.

## Dependencies

- Internal: `dragon-rider-store-guild-charter`, `dragon-rider-test` (test)
- External (non-test): `archaius-core`, `spring-context`, `spring-core`
- Used by: no other module

## Build & test

- From the repository root: `mvn -pl dragon-rider-store-ember-ledger -am test` (`-am` also builds the modules it depends on).
- `target/` is build output – never edit it or read it as source.

## Pitfalls

- Builds on `dragon-rider-store-guild-charter`.

## Subfolders

- [`src/`](src/AGENTS.md)
