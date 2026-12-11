# AGENTS.md – `dragon-rider-core`

Read the parent [AGENTS.md](../AGENTS.md) first; its rules apply here. Each subfolder has its own `AGENTS.md` with a file-by-file listing.

## Purpose

Heart of the framework: the `DragonRider` facade and the feature-toggle domain model (features, properties, strategies, audit, cache, security). Every other module depends on it. Has no runtime dependencies beyond the JDK.

## Key code

- `org.dragonrider.DragonRider` – public API entry point; `check(featureId)`, `enable/disable`, wires store, property store, audit and authorization manager.
- `core` – `Feature`, `RelicVault` (feature store interface), `ToggleDoctrine` (flip strategy interface), `ToggleContext`.
- `store` – `InMemoryRelicVault`, `RelicLedger` (JDBC feature store), `AbstractRelicVault`, JDBC mappers/query builder; `store.kv` – key/value base classes.
- `property` – typed `Property<T>` classes; `property.store` – `PropertyStore`, `InMemoryPropertyStore`, `EstateLedger` (JDBC).
- `strategy` – built-in `ToggleDoctrine`s: white/black list, ponderation, dark launch, client/server filter; `strategy.el` expression strategy; `strategy.time` office hours / release date.
- `audit` – events, `EventPublisher`, `audit.repository` (`EventRepository`, in-memory, `SettlementLedger` JDBC), `audit.proxy` audit decorators, `audit.chart` charts.
- `cache` – `DragonRiderCacheProxy`, `InMemoryCacheManager`, store-to-cache polling.
- `conf` – `XmlParser`/`XmlConfig` read the `dragon-rider-*.xsd` XML format (schemas in `src/main/resources`).
- `security` – `AuthorizationsManager`; `exception` – runtime exceptions; `mapper`, `utils`.

## Dependencies

- Internal: none
- External (non-test): none (JDK only)
- Used by: `dragon-rider-citadel-watch`, `dragon-rider-rune-ward`, `dragon-rider-security-spring`, `dragon-rider-store-council-seal`, `dragon-rider-store-dragon-hoard`, `dragon-rider-store-goblin-vault`, `dragon-rider-store-guild-charter`, `dragon-rider-store-knot-weaver`, `dragon-rider-store-phoenix-nest`, `dragon-rider-store-raven-roost`, `dragon-rider-store-rune-coffer`, `dragon-rider-store-shaman-scroll-v3`, `dragon-rider-store-sorceress-chronicle`, `dragon-rider-store-titan-hold-griffin-seal`, `dragon-rider-store-titan-hold-phoenix-vault`, `dragon-rider-store-titan-vault`, `dragon-rider-store-willow-ledger`, `dragon-rider-store-wyvern-spring`, `dragon-rider-strategy-oracle-brew`, `dragon-rider-test`, `dragon-rider-utils-json`, `dragon-rider-web`, `dragon-rider-webapi`

## Build & test

- From the repository root: `mvn -pl dragon-rider-core -am test` (`-am` also builds the modules it depends on).
- `target/` is build output – never edit it or read it as source.

## Pitfalls

- Changing an interface in `core`, `property.store` or `audit.repository` breaks every `dragon-rider-store-*` module – grep them before editing.
- XML schema versions (`dragon-rider-1.x.xsd`) are public format; add a new version instead of editing an old one.
- Core tests cannot use `dragon-rider-test` (it depends on core) – they use their own fixtures in `src/test/resources` and HSQLDB for JDBC.

## Subfolders

- [`src/`](src/AGENTS.md)
