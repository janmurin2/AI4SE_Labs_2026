# AGENTS.md – `dragon-rider-store-goblin-vault`

Read the parent [AGENTS.md](../AGENTS.md) first; its rules apply here. Each subfolder has its own `AGENTS.md` with a file-by-file listing.

## Purpose

Storage adapter: implements DragonRider's store interfaces (`RelicVault` for features, `PropertyStore`, and where present `EventRepository` for audit) on top of **Apache HBase**.

## Key code

- Main types: `GoblinVaultConnection`, `RelicVaultGoblinVault`, `PropertyStoreGoblinVault`, `EventRepositoryGoblinVault`, `mapper` – HBase row mappers.
- Tests extend the shared contract tests from `dragon-rider-test` (`RelicVaultTestSupport`, `PropertyStoreTestSupport`, `EventRepositoryTestSupport`); a new store implementation must pass them unchanged.

## Dependencies

- Internal: `dragon-rider-core`, `dragon-rider-utils-json`, `dragon-rider-test` (test)
- External (non-test): `hbase-client`
- Used by: no other module

## Build & test

- From the repository root: `mvn -pl dragon-rider-store-goblin-vault -am test` (`-am` also builds the modules it depends on).
- `target/` is build output – never edit it or read it as source.

## Pitfalls

- Some tests need the real backend running (or are `@Ignore`d); check the test class before assuming a failure is a code bug.

## Subfolders

- [`src/`](src/AGENTS.md)
