import asyncio
import asyncpg


async def test_connection():
    try:
        conn = await asyncpg.connect(
            user="postgres",
            password="123456",
            database="app_db",
            host="localhost",
            port=5432,
        )
        version = await conn.fetchval("SELECT version()")
        print(f"✅ 数据库连接成功!")
        print(f"📦 PostgreSQL 版本: {version}")

        db_name = await conn.fetchval("SELECT current_database()")
        print(f"🗄️  当前数据库: {db_name}")

        await conn.close()
        return True
    except Exception as e:
        print(f"❌ 数据库连接失败: {e}")
        return False


if __name__ == "__main__":
    asyncio.run(test_connection())

