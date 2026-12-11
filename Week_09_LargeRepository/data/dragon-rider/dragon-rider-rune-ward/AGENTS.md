# AGENTS.md – `dragon-rider-rune-ward`

Read the parent [AGENTS.md](../AGENTS.md) first; its rules apply here. Each subfolder has its own `AGENTS.md` with a file-by-file listing.

## Purpose

Spring integration: AOP feature flipping with the `@Flip` annotation, autowiring of features/properties and the `dragon-rider` Spring XML namespace + placeholder configurer.

## Key code

- `runeward` – `@Flip`, `FeatureAdvisor`, `FeatureAutoProxy` (route calls to an alternative bean when a feature is off), `ContextLocation`.
- `spring.autowire` – `@DRAGONRIDERFeature`, `@DRAGONRIDERProperty`, `AutowiredDRAGONRIDERBeanPostProcessor`.
- `spring.namespace` – XML namespace handler/parser (`DragonRiderNameSpaceHandler`).
- `spring.placeholder` – `DragonRiderPropertiesPlaceHolderConfigurer` (`@{...}` placeholders from the property store).

## Dependencies

- Internal: `dragon-rider-core`, `dragon-rider-test` (test)
- External (non-test): `slf4j-api`, `spring-context`
- Used by: `dragon-rider-herald-hall`

## Build & test

- From the repository root: `mvn -pl dragon-rider-rune-ward -am test` (`-am` also builds the modules it depends on).
- `target/` is build output – never edit it or read it as source.

## Pitfalls

- Namespace registration lives in `src/main/resources/META-INF` (`spring.handlers`, `spring.schemas`); keep it in sync with the parser classes.
- Many tests are Spring-context tests driven by XML in `src/test/resources`.

## Subfolders

- [`src/`](src/AGENTS.md)
