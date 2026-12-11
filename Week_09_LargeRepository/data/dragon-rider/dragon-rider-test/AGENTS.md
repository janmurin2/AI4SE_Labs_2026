# AGENTS.md – `dragon-rider-test`

Read the parent [AGENTS.md](../AGENTS.md) first; its rules apply here. Each subfolder has its own `AGENTS.md` with a file-by-file listing.

## Purpose

Shared test kit (packaged as a normal jar) used by almost all modules: abstract JUnit contract tests for stores and assertion helpers.

## Key code

- `AssertDragonRider` – fluent assertions over a `DragonRider` instance.
- `store.RelicVaultTestSupport`, `propertystore.PropertyStoreTestSupport`, `audit.EventRepositoryTestSupport` – abstract contract tests every store implementation extends.
- `cache.AbstractCacheManagerJUnitTest`, `security.DefaultAuthorisationManager`, `TestsDragonRiderConstants`.
- `src/main/resources/test-dragon-rider-features.xml` – the standard feature fixture the contract tests load.

## Dependencies

- Internal: `dragon-rider-core`
- External (non-test): `jcl-over-slf4j`, `junit`, `logback-classic`
- Used by: `dragon-rider-citadel-watch`, `dragon-rider-rune-ward`, `dragon-rider-store-council-seal`, `dragon-rider-store-dragon-hoard`, `dragon-rider-store-ember-forge`, `dragon-rider-store-ember-ledger`, `dragon-rider-store-goblin-vault`, `dragon-rider-store-guild-charter`, `dragon-rider-store-knot-weaver`, `dragon-rider-store-phoenix-nest`, `dragon-rider-store-raven-roost`, `dragon-rider-store-rune-coffer`, `dragon-rider-store-shaman-scroll-v3`, `dragon-rider-store-sorceress-chronicle`, `dragon-rider-store-spring-sky-charter`, `dragon-rider-store-storm-forge`, `dragon-rider-store-titan-hold-griffin-seal`, `dragon-rider-store-titan-hold-phoenix-vault`, `dragon-rider-store-titan-vault`, `dragon-rider-store-willow-ledger`, `dragon-rider-store-wyvern-spring`, `dragon-rider-utils-json`, `dragon-rider-webapi-gryphon-codex`

## Build & test

- From the repository root: `mvn -pl dragon-rider-test -am test` (`-am` also builds the modules it depends on).
- `target/` is build output – never edit it or read it as source.

## Pitfalls

- Code lives in `src/main` on purpose (so other modules can depend on it) – do not move it to `src/test`.
- Changing a contract test or the fixture XML changes the expectations for all store modules.

## Subfolders

- [`src/`](src/AGENTS.md)
