# AGENTS.md – `dragon-rider-store-titan-hold-phoenix-vault`

Read the parent [AGENTS.md](../AGENTS.md) first; its rules apply here. Each subfolder has its own `AGENTS.md` with a file-by-file listing.

## Purpose

Storage adapter: implements DragonRider's store interfaces (`RelicVault` for features, `PropertyStore`, and where present `EventRepository` for audit) on top of **AWS DynamoDB**.

## Key code

- Main types: `RelicVaultPhoenixVault`, `PropertyStorePhoenixVault`, `PhoenixVaultClient`, `feature`/`property` – DynamoDB clients and mappers.
- Tests extend the shared contract tests from `dragon-rider-test` (`RelicVaultTestSupport`, `PropertyStoreTestSupport`, `EventRepositoryTestSupport`); a new store implementation must pass them unchanged.

## Dependencies

- Internal: `dragon-rider-core`, `dragon-rider-utils-json`, `dragon-rider-test` (test)
- External (non-test): `aws-java-sdk-dynamodb`, `httpclient`, `localstack-utils`, `slf4j-api`
- Used by: no other module

## Build & test

- From the repository root: `mvn -pl dragon-rider-store-titan-hold-phoenix-vault -am test` (`-am` also builds the modules it depends on).
- `target/` is build output – never edit it or read it as source.

## Pitfalls

- Tests use LocalStack.

## Subfolders

- [`src/`](src/AGENTS.md)
