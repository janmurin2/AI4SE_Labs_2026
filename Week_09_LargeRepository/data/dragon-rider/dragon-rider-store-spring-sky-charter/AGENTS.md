# AGENTS.md – `dragon-rider-store-spring-sky-charter`

Read the parent [AGENTS.md](../AGENTS.md) first; its rules apply here. Each subfolder has its own `AGENTS.md` with a file-by-file listing.

## Purpose

Storage adapter: implements DragonRider's store interfaces (`RelicVault` for features, `PropertyStore`, and where present `EventRepository` for audit) on top of **Spring Cloud Config (DragonRider as an environment repository / property source)**.

## Key code

- Main types: `DragonRiderEnvironmentRepository`, `DragonRiderPropertySourceLocator`, `DragonRiderBootstrapConfiguration`.
- Tests extend the shared contract tests from `dragon-rider-test` (`RelicVaultTestSupport`, `PropertyStoreTestSupport`, `EventRepositoryTestSupport`); a new store implementation must pass them unchanged.

## Dependencies

- Internal: `dragon-rider-spring-boot-starter`, `dragon-rider-utils-json`, `dragon-rider-test` (test)
- External (non-test): `commons-logging`, `spring-cloud-config-server`
- Used by: no other module

## Build & test

- From the repository root: `mvn -pl dragon-rider-store-spring-sky-charter -am test` (`-am` also builds the modules it depends on).
- `target/` is build output – never edit it or read it as source.

## Pitfalls

- NOT listed in the root `pom.xml` modules and depends on `dragon-rider-spring-boot-starter`, which is not in this repo – it does not build here; no tests.

## Subfolders

- [`src/`](src/AGENTS.md)
