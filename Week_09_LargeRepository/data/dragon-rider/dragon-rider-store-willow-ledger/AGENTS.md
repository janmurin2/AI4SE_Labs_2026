# AGENTS.md – `dragon-rider-store-willow-ledger`

Read the parent [AGENTS.md](../AGENTS.md) first; its rules apply here. Each subfolder has its own `AGENTS.md` with a file-by-file listing.

## Purpose

Storage adapter: implements DragonRider's store interfaces (`RelicVault` for features, `PropertyStore`, and where present `EventRepository` for audit) on top of **Spring JDBC (`JdbcTemplate`)**.

## Key code

- Main types: `store` – `CustodyLedger` (features), `TreasuryLedger` (properties), `AuditLedger` (events); `store.rowmapper` row mappers, `store.dto`.
- Tests extend the shared contract tests from `dragon-rider-test` (`RelicVaultTestSupport`, `PropertyStoreTestSupport`, `EventRepositoryTestSupport`); a new store implementation must pass them unchanged.

## Dependencies

- Internal: `dragon-rider-core`, `dragon-rider-test` (test)
- External (non-test): `spring-context`, `spring-jdbc`
- Used by: no other module

## Build & test

- From the repository root: `mvn -pl dragon-rider-store-willow-ledger -am test` (`-am` also builds the modules it depends on).
- `target/` is build output – never edit it or read it as source.

## Pitfalls

- Tests run against HSQLDB with schema from `src/test/resources`.

## Subfolders

- [`src/`](src/AGENTS.md)
