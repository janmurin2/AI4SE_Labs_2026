# AGENTS.md – `dragon-rider-web`

Read the parent [AGENTS.md](../AGENTS.md) first; its rules apply here. Each subfolder has its own `AGENTS.md` with a file-by-file listing.

## Purpose

Embedded web administration console (servlet + Thymeleaf) and JSP/Thymeleaf tags to show or hide page parts by feature.

## Key code

- `DragonRiderDispatcherServlet` – console servlet; `web.controller` – one controller per console page (features, properties, audit, settings, …).
- `web.taglib` – JSP tags `FeatureTagEnable`/`FeatureTagDisable`; `web.thymeleaf` – `DRAGONRIDERDialect` and attribute processors.
- `web.console` / `HeraldServlet` – legacy single-page console; `web.embedded` – embedded resources.
- `src/main/resources` – `views/` templates, `static/` js/css/img, `dragon-rider-messages_*.properties` i18n, `META-INF/tags/dragon-rider.tld`.

## Dependencies

- Internal: `dragon-rider-core`
- External (non-test): `activation`, `commons-fileupload`, `commons-io`, `jaxb-api`, `jcl-over-slf4j`, `jsp-api`, `jstl`, `servlet-api`, `taglibs-standard-impl`, `thymeleaf`
- Used by: no other module

## Build & test

- From the repository root: `mvn -pl dragon-rider-web -am test` (`-am` also builds the modules it depends on).
- `target/` is build output – never edit it or read it as source.

## Pitfalls

- Adding a UI text means adding the key to every `dragon-rider-messages_*.properties` locale.
- Servlet/JSP APIs are `provided` – the host container supplies them.

## Subfolders

- [`src/`](src/AGENTS.md)
