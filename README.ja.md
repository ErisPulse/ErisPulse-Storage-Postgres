[English](README.md) | [简体中文](README.zh-CN.md) | [繁體中文](README.zh-TW.md) | [日本語](README.ja.md) | [Русский](README.ru.md)

<div align="center">

<img src="https://raw.githubusercontent.com/ErisPulse/ErisPulse/main/.github/assets/ErisPulseLogo.png" width="180" alt="ErisPulse-Storage-Postgres" />

# ErisPulse-Storage-Postgres

**ErisPulse の PostgreSQL ストレージドライバー——非同期ネイティブ、フェイルソフト、設定だけで切替可能。**

<p>
  <a href="./LICENSE"><img src="https://img.shields.io/badge/License-MIT-blue?style=for-the-badge" alt="License"></a>
  <img src="https://raw.githubusercontent.com/ErisPulse/.github/main/assets/badges/official.svg" alt="ErisPulse Official">
</p>

</div>

---

[ErisPulse](https://github.com/ErisPulse/ErisPulse) フレームワークのストレージドライバーです。[asyncpg](https://github.com/MagicStack/asyncpg) を基盤とします。インストール後に `storage.backend` を `postgres` に設定すると、`sdk.storage` が PostgreSQL になります。インターフェースは SQLite と完全に同一のため、ビジネスコードの変更は不要です。

> ドライバーはフレームワークがレジストリ経由で読み込みます。**ビジネスコードでは必ず `sdk.storage` を使用してください**。バックエンドクラスを直接 import しないでください。

## インストール

```bash
pip install ErisPulse[postgres]
```

フレームワーク 2.13 以降では、この extras は本パッケージの互換エントリです。直接インストールしても等価です：

```bash
pip install ErisPulse-Storage-Postgres
```

`ErisPulse>=2.12.1,<3` と `asyncpg` が必要です。フレームワーク 2.13 以降の `ErisPulse[postgres]` は本パッケージを取得します。2.12.x ではこの extras が `asyncpg` を直接インストールします。

## 有効化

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

設定値は組み込み時代と完全に同一で、未指定の項目は宣言済みのデフォルト値になります。別名 `postgresql` も使用できます。起動時にフレームワークが entry-points グループ `erispulse.driver.storage` 経由でバックエンドを自動検出・登録するため、他のコード変更は不要です。

## 使い方

```python
from ErisPulse import sdk

# backend = "postgres" のとき、sdk.storage は PostgreSQL バックエンドです。
await sdk.storage.aset("greeting", {"hello": "world"})
value = await sdk.storage.aget("greeting")
```

## 動作

- インターフェースは SQLite / MySQL ドライバーと完全に同一で、バックエンド切替にコード変更は不要です。
- フェイルソフト：接続失敗はフレームワークをブロックせず、クラッシュさせません。プール再試行を使い切るとクールダウンに入り、その間のストレージ操作は即時失敗し、クールダウン終了後に自動で再接続を試みます。
- 文字列パラメータ内の NUL バイト（`0x00`）はドライバーに到達する前に除去されます（PostgreSQL の `text` は受け付けません）。
- 接続パラメータの変更は再起動で反映されます（設定ホットリロード時に再起動リマインダーのログを出力）。

## 組み込み PostgreSQL からの移行

設定はそのままで、本パッケージを追加インストールするだけです。旧 import パス `ErisPulse.Core.storage.postgres` は移行期の互換シム（非推奨）として残り、本パッケージを re-export します。推奨されるストレージの利用方法ではありません。

詳細はフレームワークドキュメント `docs/zh-CN/advanced/storage-backends.md` を参照してください。

---

<div align="center">

**Related** · [ErisPulse](https://github.com/ErisPulse/ErisPulse) · [Storage-MySQL](https://github.com/ErisPulse/ErisPulse-Storage-MySQL) · [ドキュメント](https://www.erisdev.com) · [Issues](https://github.com/ErisPulse/ErisPulse-Storage-Postgres/issues)

</div>
