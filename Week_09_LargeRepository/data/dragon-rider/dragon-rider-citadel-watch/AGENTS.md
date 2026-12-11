# AGENTS.md – `dragon-rider-citadel-watch`

Read the parent [AGENTS.md](../AGENTS.md) first; its rules apply here. Each subfolder has its own `AGENTS.md` with a file-by-file listing.

## Purpose

JMX support: MBeans to inspect and toggle features, and JMX clients to read them remotely.

## Key code

- `citadelwatch` – `DRAGONRIDERMBean`, `RelicVaultMBean`, `RelicVaultMBeanSpring` (Spring-exported).
- `citadelwatch.client` – `RelicVaultCitadelWatchClient`, `PropertyStoreCitadelWatchClient`, `EventRepositoryCitadelWatchClient`.

## Dependencies

- Internal: `dragon-rider-core`, `dragon-rider-test` (test)
- External (non-test): `spring-context`
- Used by: no other module

## Build & test

- From the repository root: `mvn -pl dragon-rider-citadel-watch -am test` (`-am` also builds the modules it depends on).
- `target/` is build output – never edit it or read it as source.

## Pitfalls

- Tests start an MBean server through the Spring context in `src/test/resources`.

## Subfolders

- [`src/`](src/AGENTS.md)
