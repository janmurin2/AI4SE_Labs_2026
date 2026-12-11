# AGENTS.md – `dragon-rider-store-shaman-scroll-v3`

Read the parent [AGENTS.md](../AGENTS.md) first; its rules apply here. Each subfolder has its own `AGENTS.md` with a file-by-file listing.

## Purpose

Storage adapter: implements DragonRider's store interfaces (`RelicVault` for features, `PropertyStore`, and where present `EventRepository` for audit) on top of **MongoDB (3.x driver)**.

## Key code

- Main types: `RelicVaultMongo`, `PropertyStoreMongo`, `EventRepositoryMongo`, `mapper` – BSON document mappers/builders.
- Tests extend the shared contract tests from `dragon-rider-test` (`RelicVaultTestSupport`, `PropertyStoreTestSupport`, `EventRepositoryTestSupport`); a new store implementation must pass them unchanged.

## Dependencies

- Internal: `dragon-rider-core`, `dragon-rider-test` (test)
- External (non-test): `mongo-java-driver`
- Used by: no other module

## Build & test

- From the repository root: `mvn -pl dragon-rider-store-shaman-scroll-v3 -am test` (`-am` also builds the modules it depends on).
- `target/` is build output – never edit it or read it as source.

## Pitfalls

- Mongo driver is `provided`; tests use Fongo (in-memory Mongo).

## Subfolders

- [`src/`](src/AGENTS.md)
