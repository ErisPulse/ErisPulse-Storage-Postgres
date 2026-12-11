[English](README.md) | [简体中文](README.zh-CN.md) | [繁體中文](README.zh-TW.md) | [日本語](README.ja.md) | [Русский](README.ru.md)

<div align="center">

<img src="https://raw.githubusercontent.com/ErisPulse/ErisPulse/main/.github/assets/ErisPulseLogo.png" width="180" alt="ErisPulse-Storage-Postgres" />

# ErisPulse-Storage-Postgres

**Хранилище PostgreSQL для ErisPulse — асинхронное, отказоустойчивое, переключается настройкой.**

<p>
  <a href="./LICENSE"><img src="https://img.shields.io/badge/License-MIT-blue?style=for-the-badge" alt="License"></a>
  <img src="https://raw.githubusercontent.com/ErisPulse/.github/main/assets/badges/official.svg" alt="ErisPulse Official">
</p>

</div>

---

Драйвер хранилища для фреймворка [ErisPulse](https://github.com/ErisPulse/ErisPulse), построенный на [asyncpg](https://github.com/MagicStack/asyncpg). Установите пакет, укажите `storage.backend = "postgres"` — и `sdk.storage` работает с PostgreSQL. Интерфейс идентичен SQLite, поэтому бизнес-код не меняется.

> Драйверы загружаются фреймворком через реестр. **Всегда используйте `sdk.storage`** — не импортируйте класс бэкенда в бизнес-коде.

## Установка

```bash
pip install ErisPulse[postgres]
```

В фреймворке 2.13+ этот extras — совместимый вход в данный пакет; прямая установка эквивалентна:

```bash
pip install ErisPulse-Storage-Postgres
```

Требуется `ErisPulse>=2.12.1,<3` и `asyncpg`. В фреймворке 2.13+ extras `ErisPulse[postgres]` подтягивает этот пакет; в 2.12.x тот же extras устанавливает `asyncpg` напрямую.

## Включение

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

Значения настроек полностью совпадают с периодом встроенной реализации; неуказанные поля берут объявленные значения по умолчанию; псевдоним `postgresql` также работает. При запуске фреймворк автоматически обнаруживает и регистрирует бэкенд через группу entry-points `erispulse.driver.storage` — другие изменения кода не нужны.

## Использование

```python
from ErisPulse import sdk

# При backend = "postgres" sdk.storage — это бэкенд PostgreSQL.
await sdk.storage.aset("greeting", {"hello": "world"})
value = await sdk.storage.aget("greeting")
```

## Поведение

- Интерфейс идентичен драйверам SQLite / MySQL — переключение бэкенда не требует изменений кода.
- Отказоустойчивость: сбой подключения не блокирует и не роняет фреймворк. После исчерпания повторов создания пула включается период охлаждения, в течение которого операции хранилища быстро завершаются неудачей, а по его окончании выполняется автоматическая повторная попытка подключения.
- Байты NUL (`0x00`) в строковых параметрах удаляются до передачи драйверу (тип `text` в PostgreSQL их не принимает).
- Изменения параметров подключения вступают в силу после перезапуска (при горячей перезагрузке конфигурации выводится напоминание в журнал).

## Миграция со встроенного PostgreSQL

Конфигурация не меняется — просто установите этот пакет. Старый путь импорта `ErisPulse.Core.storage.postgres` остаётся совместимым шимом на переходный период (устарел), он реэкспортирует этот пакет и не является рекомендуемым способом работы с хранилищем.

Полное описание: документация фреймворка `docs/zh-CN/advanced/storage-backends.md`.

---

<div align="center">

**Related** · [ErisPulse](https://github.com/ErisPulse/ErisPulse) · [Storage-MySQL](https://github.com/ErisPulse/ErisPulse-Storage-MySQL) · [Документация](https://www.erisdev.com) · [Issues](https://github.com/ErisPulse/ErisPulse-Storage-Postgres/issues)

</div>
