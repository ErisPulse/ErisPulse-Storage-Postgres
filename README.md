[English](README.md) | [简体中文](README.zh-CN.md) | [繁體中文](README.zh-TW.md) | [日本語](README.ja.md) | [Русский](README.ru.md)

<div align="center">

<img src="https://raw.githubusercontent.com/ErisPulse/ErisPulse/main/.github/assets/ErisPulseLogo.png" width="180" alt="ErisPulse-Storage-Postgres" />

# ErisPulse-Storage-Postgres

**PostgreSQL storage for ErisPulse — async-native, fail-soft, drop-in via config.**

<p>
  <a href="./LICENSE"><img src="https://img.shields.io/badge/License-MIT-blue?style=for-the-badge" alt="License"></a>
  <img src="https://raw.githubusercontent.com/ErisPulse/.github/main/assets/badges/official.svg" alt="ErisPulse Official">
</p>

</div>

---

A storage driver for the [ErisPulse](https://github.com/ErisPulse/ErisPulse) framework, built on [asyncpg](https://github.com/MagicStack/asyncpg). Install it, point `storage.backend` at `postgres`, and `sdk.storage` speaks PostgreSQL — the API is identical to SQLite, so business code never changes.

> Drivers are loaded by the framework through the registry. **Always use `sdk.storage`** — never import the backend class in business code.

## Install

```bash
pip install ErisPulse[postgres]
```

On framework 2.13+ the extra is a compatibility alias for this package; installing it directly works too:

```bash
pip install ErisPulse-Storage-Postgres
```

Requires `ErisPulse>=2.12.1,<3` and `asyncpg`. On framework 2.13+ the `ErisPulse[postgres]` extra pulls this package; on 2.12.x the extra installs `asyncpg` directly.

## Enable

```toml
[ErisPulse.storage]
backend = "postgres"

[ErisPulse.storage.postgres]
host = "127.0.0.1"
port = 5432
user = "erispulse"
password = ""
database = "erispulse"
pool_min = 1
pool_max = 10
```

Config keys are unchanged from when PostgreSQL was built in; omitted fields fall back to declared defaults. The alias `postgresql` works too. On startup the framework discovers and registers the backend via the `erispulse.driver.storage` entry-point group — no code change needed.

## Use

```python
from ErisPulse import sdk

# With backend = "postgres", sdk.storage IS the PostgreSQL backend.
await sdk.storage.aset("greeting", {"hello": "world"})
value = await sdk.storage.aget("greeting")
```

## Behavior

- Same interface as the SQLite / MySQL drivers — switching backends is zero code change.
- Fail-soft: connection failure never blocks or crashes the framework. After pool retries are exhausted it enters a cooldown, storage operations fail fast, and it probes again when the cooldown ends.
- NUL bytes (`0x00`) in string parameters are stripped before reaching the driver (PostgreSQL `text` rejects them).
- Connection parameter changes take effect on restart (a reminder is logged on config hot-reload).

## Migrating from built-in PostgreSQL

Config stays the same — just install the package. The legacy import path `ErisPulse.Core.storage.postgres` remains as a compatibility shim during the transition (deprecated); it re-exports this package and is not the recommended way to consume storage.

Full reference: framework `docs/zh-CN/advanced/storage-backends.md`.

---

<div align="center">

**Related** · [ErisPulse](https://github.com/ErisPulse/ErisPulse) · [Storage-MySQL](https://github.com/ErisPulse/ErisPulse-Storage-MySQL) · [Documentation](https://www.erisdev.com) · [Issues](https://github.com/ErisPulse/ErisPulse-Storage-Postgres/issues)

</div>
