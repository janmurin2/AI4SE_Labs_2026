# AGENTS.md – `dragon-rider-store-rune-coffer`

Read the parent [AGENTS.md](../AGENTS.md) first; its rules apply here. Each subfolder has its own `AGENTS.md` with a file-by-file listing.

## Purpose

Storage adapter: implements DragonRider's store interfaces (`RelicVault` for features, `PropertyStore`, and where present `EventRepository` for audit) on top of **JCache (JSR-107) – generic cache-backed store**.

## Key code

- Main types: `RelicVaultRuneCoffer`, `PropertyStoreRuneCoffer`, `DragonRiderRuneCofferManager`.
- Tests extend the shared contract tests from `dragon-rider-test` (`RelicVaultTestSupport`, `PropertyStoreTestSupport`, `EventRepositoryTestSupport`); a new store implementation must pass them unchanged.

## Dependencies

- Internal: `dragon-rider-core`, `dragon-rider-test` (test)
- External (non-test): `cache-api`, `jansi`
- Used by: `dragon-rider-herald-hall`, `dragon-rider-store-ember-forge`, `dragon-rider-store-storm-forge`

## Build & test

- From the repository root: `mvn -pl dragon-rider-store-rune-coffer -am test` (`-am` also builds the modules it depends on).
- `target/` is build output – never edit it or read it as source.

## Pitfalls

- Base for `ember-forge` and `storm-forge`; changes here affect both.

## Subfolders

- [`src/`](src/AGENTS.md)
