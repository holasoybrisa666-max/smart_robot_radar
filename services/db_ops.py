# services/db_ops.py
from sqlalchemy.dialects.postgresql import insert
from sqlalchemy import func
from services.db import SessionLocal
from services.models import Post  # 确保模型名叫 Post

def upsert_posts(rows, *, update_on_conflict=False):
    """
    rows: List[dict]，键至少包含：
      platform, external_id, author, title, content, url, created_utc
    update_on_conflict:
      False -> 冲突时忽略（DO NOTHING）
      True  -> 冲突时更新（DO UPDATE）
    返回真正插入/更新成功的行数（注意：DO NOTHING 时是插入成功的行数）
    """
    if not rows:
        return 0

    stmt = insert(Post).values(rows)

    if update_on_conflict:
        # 触发唯一冲突时，更新这些字段（按需增减）
        stmt = stmt.on_conflict_do_update(
            constraint="uix_platform_external",  # 也可用 index_elements=["platform","external_id"]
            set_={
                "author": stmt.excluded.author,
                "title": stmt.excluded.title,
                "content": stmt.excluded.content,
                "url": stmt.excluded.url,
                "created_utc": stmt.excluded.created_utc,
                "updated_at": func.now(),  # 若模型里有 updated_at
            },
        )
    else:
        # 触发唯一冲突时，什么都不做（静默跳过）
        stmt = stmt.on_conflict_do_nothing(
            constraint="uix_platform_external"
        )

    with SessionLocal() as db:
        result = db.execute(stmt)
        db.commit()
        return result.rowcount
