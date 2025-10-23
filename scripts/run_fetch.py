from dotenv import load_dotenv
from sqlalchemy.dialects.postgresql import insert
from sqlalchemy import func
from services.db import SessionLocal, init_db
from services.models import Post
from services.reddit_api import search_posts


def main():
    load_dotenv()
    init_db()
    db = SessionLocal()

    try:
        # 从 Reddit API 抓取帖子数据
        posts = list(search_posts())
        print(f"🔍 Fetched {len(posts)} posts from Reddit API.")

        if not posts:
            print("⚠️ No new posts found.")
            return

        # 批内去重（防止同一批多次抓到相同帖子）
        seen = set()
        unique_posts = []
        for p in posts:
            key = (p["platform"], p["external_id"])
            if key not in seen:
                seen.add(key)
                unique_posts.append(p)

        print(f"📦 After deduplication: {len(unique_posts)} posts to insert/update.")

        # 使用 PostgreSQL 的 ON CONFLICT DO NOTHING 语法（UPSERT）
        stmt = insert(Post).values(unique_posts)
        stmt = stmt.on_conflict_do_nothing(
            constraint="uix_platform_external"  # 你模型里的唯一约束名
        )

        result = db.execute(stmt)
        db.commit()

        print(f"✅ Inserted {result.rowcount} new posts (duplicates skipped).")

    except Exception as e:
        db.rollback()
        print(f"❌ Error: {e}")
    finally:
        db.close()


if __name__ == "__main__":
    main()
