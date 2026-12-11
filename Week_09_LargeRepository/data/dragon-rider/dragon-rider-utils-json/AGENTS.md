# AGENTS.md – `dragon-rider-utils-json`

Read the parent [AGENTS.md](../AGENTS.md) first; its rules apply here. Each subfolder has its own `AGENTS.md` with a file-by-file listing.

## Purpose

JSON (Jackson) serialization of features, properties and events, reused by the web API and most NoSQL store modules.

## Key code

- `utils.json` – `FeatureJsonParser`, `PropertyJsonParser`, `EventJsonParser`, `DragonRiderCustomObjectMapper`.
- `utils.mapping` – `JsonStringFeatureMapper`, `JsonStringPropertyMapper`, `JsonStringEventMapper` (domain <-> JSON string).

## Dependencies

- Internal: `dragon-rider-core`, `dragon-rider-test` (test)
- External (non-test): `jackson-databind`
- Used by: `dragon-rider-store-council-seal`, `dragon-rider-store-dragon-hoard`, `dragon-rider-store-goblin-vault`, `dragon-rider-store-knot-weaver`, `dragon-rider-store-phoenix-nest`, `dragon-rider-store-raven-roost`, `dragon-rider-store-sorceress-chronicle`, `dragon-rider-store-spring-sky-charter`, `dragon-rider-store-titan-hold-phoenix-vault`, `dragon-rider-store-titan-vault`, `dragon-rider-webapi`, `dragon-rider-webapi-gryphon-codex`

## Build & test

- From the repository root: `mvn -pl dragon-rider-utils-json -am test` (`-am` also builds the modules it depends on).
- `target/` is build output – never edit it or read it as source.

## Pitfalls

- The JSON shape is the persisted format of several stores and the REST API – keep it backward compatible.

## Subfolders

- [`src/`](src/AGENTS.md)
