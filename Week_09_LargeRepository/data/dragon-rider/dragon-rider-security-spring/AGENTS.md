# AGENTS.md – `dragon-rider-security-spring`

Read the parent [AGENTS.md](../AGENTS.md) first; its rules apply here. Each subfolder has its own `AGENTS.md` with a file-by-file listing.

## Purpose

`AuthorizationsManager` implementation backed by Spring Security (roles of the current authenticated user).

## Key code

- `org.dragonrider.security.SpringSecurityAuthorisationManager`.

## Dependencies

- Internal: `dragon-rider-core`
- External (non-test): `spring-context`, `spring-security-config`, `spring-security-core`, `spring-security-web`
- Used by: no other module

## Build & test

- From the repository root: `mvn -pl dragon-rider-security-spring -am test` (`-am` also builds the modules it depends on).
- `target/` is build output – never edit it or read it as source.

## Pitfalls

- Package name `org.dragonrider.security` is shared with core – do not add classes that clash with core's.

## Subfolders

- [`src/`](src/AGENTS.md)
