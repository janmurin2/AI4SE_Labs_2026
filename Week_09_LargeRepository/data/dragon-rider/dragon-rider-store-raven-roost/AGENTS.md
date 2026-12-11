# AGENTS.md – `dragon-rider-store-raven-roost`

Read the parent [AGENTS.md](../AGENTS.md) first; its rules apply here. Each subfolder has its own `AGENTS.md` with a file-by-file listing.

## Purpose

Storage adapter: implements DragonRider's store interfaces (`RelicVault` for features, `PropertyStore`, and where present `EventRepository` for audit) on top of **Ehcache 2**.

## Key code

- Main types: `RelicVaultRavenRoost`, `PropertyStoreRavenRoost`, `EventRepositoryRavenRoost`, `FeatureCacheProviderRavenRoost`, `DragonRiderRavenRoostWrapper`.
- Tests extend the shared contract tests from `dragon-rider-test` (`RelicVaultTestSupport`, `PropertyStoreTestSupport`, `EventRepositoryTestSupport`); a new store implementation must pass them unchanged.

## Dependencies

- Internal: `dragon-rider-core`, `dragon-rider-utils-json`, `dragon-rider-test` (test)
- External (non-test): `ehcache`
- Used by: no other module

## Build & test

- From the repository root: `mvn -pl dragon-rider-store-raven-roost -am test` (`-am` also builds the modules it depends on).
- `target/` is build output – never edit it or read it as source.

## Pitfalls

- Classes sit in the generic packages `org.dragonrider.store` / `org.dragonrider.cache`.

## Subfolders

- [`src/`](src/AGENTS.md)
