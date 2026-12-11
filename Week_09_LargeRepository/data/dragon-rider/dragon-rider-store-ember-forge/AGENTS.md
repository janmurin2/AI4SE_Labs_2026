# AGENTS.md – `dragon-rider-store-ember-forge`

Read the parent [AGENTS.md](../AGENTS.md) first; its rules apply here. Each subfolder has its own `AGENTS.md` with a file-by-file listing.

## Purpose

Storage adapter: implements DragonRider's store interfaces (`RelicVault` for features, `PropertyStore`, and where present `EventRepository` for audit) on top of **Apache Ignite (via JCache from rune-coffer)**.

## Key code

- Main types: `RelicVaultEmberForge`, `PropertyStoreEmberForge`, `DragonRiderCacheManagerEmberForge`, Ignite JCache provider.
- Tests extend the shared contract tests from `dragon-rider-test` (`RelicVaultTestSupport`, `PropertyStoreTestSupport`, `EventRepositoryTestSupport`); a new store implementation must pass them unchanged.

## Dependencies

- Internal: `dragon-rider-store-rune-coffer`, `dragon-rider-test` (test)
- External (non-test): `ignite-core`, `jansi`
- Used by: no other module

## Build & test

- From the repository root: `mvn -pl dragon-rider-store-ember-forge -am test` (`-am` also builds the modules it depends on).
- `target/` is build output – never edit it or read it as source.

## Pitfalls

- Builds on `dragon-rider-store-rune-coffer`.

## Subfolders

- [`src/`](src/AGENTS.md)
