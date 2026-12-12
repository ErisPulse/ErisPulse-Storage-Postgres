# 更新日志

所有版本更新遵循 [语义化版本控制](https://semver.org/lang/zh-CN/) 规范。同一版本内多次修改更新既有条目为最终形态，不追加过程记录。

## [0.1.4] - 未发布

### 变更

- 框架兼容地板提升至 `ErisPulse>=2.13.0.dev0,<3`（2.13 预发布口径）；存储类 `min_sdk_version="2.13.0.dev0"`，五语 README 安装要求同步。

## [0.1.3] - 未发布

### 变更

- 声明框架兼容上界：`ErisPulse>=2.12.1,<3`。
- 存储类声明 `min_sdk_version="2.12.1"`；CI lint job 内含 MIN_SDK 声明检查 step。
- README 补齐繁體中文 / 日本語 / Русский 三语，安装要求与发行元数据一致（框架最低 2.12.1；`ErisPulse[postgres]` 兼容代理自框架 2.13 起指向本包）。

## [0.1.2] - 2026/12/10

### 变更

- 框架最低版本降至 2.12.1（驱动注册接口 `register_storage_backend` 自 2.12.1 提供）。

## [0.1.1] - 2026/12/10

### 变更

- 版本号重发：包内容与 0.1.0 一致，仅发行元数据版本号变化。

## [0.1.0] - 2026/12/10

### 新增

- 首个独立发行：PostgreSQL 存储后端驱动包（asyncpg 异步原生），经 entry-points 组 `erispulse.driver.storage` 自注册 `postgres` 后端（别名 `postgresql`）；配置键与 `sdk.storage` 接口与框架内置实现一致。
