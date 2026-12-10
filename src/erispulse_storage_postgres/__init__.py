"""
ErisPulse PostgreSQL 存储后端包（asyncpg 异步原生实现）

经 entry-points 组 ``erispulse.driver.storage`` 被框架发现；模块导入时
自注册 ``postgres`` 后端。``ErisPulse.storage.backend = "postgres"``
（或 "postgresql"）启用，连接参数来自 ``ErisPulse.storage.postgres`` 配置节。
"""

from ErisPulse.Core.storage import register_storage_backend

from .postgres import PostgresConfig, PostgresDialect, PostgresStorage

__version__ = "0.1.2"

register_storage_backend("postgres", PostgresStorage)

__all__ = ["PostgresConfig", "PostgresDialect", "PostgresStorage"]