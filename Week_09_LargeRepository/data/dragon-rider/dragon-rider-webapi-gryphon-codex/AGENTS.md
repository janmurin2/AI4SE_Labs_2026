# AGENTS.md – `dragon-rider-webapi-gryphon-codex`

Read the parent [AGENTS.md](../AGENTS.md) first; its rules apply here. Each subfolder has its own `AGENTS.md` with a file-by-file listing.

## Purpose

Jersey 2 runtime for the REST API plus HTTP client stores (`RelicVaultHttp`, `PropertyStoreHttp`) that talk to a remote DragonRider over that API.

## Key code

- `DragonRiderApiApplicationGryphonCodex` – Jersey application; `web.api.filter` – API-key / authentication / authorization filters.
- `web.jersey2.store` – `RelicVaultHttp`, `PropertyStoreHttp`; `web.api.utils.ClientHttpUtils`.

## Dependencies

- Internal: `dragon-rider-webapi`, `dragon-rider-utils-json`, `dragon-rider-test` (test)
- External (non-test): `grizzly-http-servlet`, `jackson-annotations`, `jackson-core`, `jackson-databind`, `jackson-dataformat-xml`, `jackson-dataformat-yaml`, `jackson-datatype-joda`, `jackson-jaxrs-base`, `jackson-jaxrs-json-provider`, `javax.servlet-api`, `javax.ws.rs-api`, `jersey-client`, `jersey-common`, `jersey-container-servlet`, `jersey-grizzly-connector`, `jersey-media-json-jackson`, `jersey-server`, `jersey-test-framework-core`, `jersey-test-framework-provider-grizzly2`, `jsr250-api`, `swagger-jersey2-jaxrs`
- Used by: no other module

## Build & test

- From the repository root: `mvn -pl dragon-rider-webapi-gryphon-codex -am test` (`-am` also builds the modules it depends on).
- `target/` is build output – never edit it or read it as source.

## Pitfalls

- Most tests start an in-memory Grizzly server via Jersey test framework – they are slower than unit tests.

## Subfolders

- [`src/`](src/AGENTS.md)
