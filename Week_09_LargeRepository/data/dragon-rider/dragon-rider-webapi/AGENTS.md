# AGENTS.md – `dragon-rider-webapi`

Read the parent [AGENTS.md](../AGENTS.md) first; its rules apply here. Each subfolder has its own `AGENTS.md` with a file-by-file listing.

## Purpose

JAX-RS (JSR-311) REST resources and API beans for remote access to features, properties, groups and monitoring; framework-neutral, no Jersey dependency.

## Key code

- `web.api.resources` – `DragonRiderResource`, `RelicVaultResource`, `FeatureResource`, `GroupResource`, `PropertyStoreResource`, `PropertyResource`, `MonitoringResource`.
- `web.api.resources.domain` – `*ApiBean` DTOs returned by the API.
- `web.api.security` – `DragonRiderSecurityContext`, `DRAGONRIDERSecurityContextHolder`; Swagger config in `DragonRiderSwaggerConfiguration`.

## Dependencies

- Internal: `dragon-rider-core`, `dragon-rider-utils-json`
- External (non-test): `jackson-annotations`, `jsr250-api`, `jsr311-api`, `swagger-annotations`, `swagger-jaxrs`
- Used by: `dragon-rider-webapi-gryphon-codex`

## Build & test

- From the repository root: `mvn -pl dragon-rider-webapi -am test` (`-am` also builds the modules it depends on).
- `target/` is build output – never edit it or read it as source.

## Pitfalls

- No tests here – the resources are tested in `dragon-rider-webapi-gryphon-codex`.
- ApiBean field names are the public JSON contract.

## Subfolders

- [`src/`](src/AGENTS.md)
