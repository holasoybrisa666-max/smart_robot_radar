from services.db import SessionLocal, init_db
from services.models import Post, Analysis
from services.openai_analysis import analyze_text

BATCH_LIMIT = 50

def main():
    init_db()
    db = SessionLocal()
    created = 0
    try:
        posts = db.query(Post).outerjoin(Analysis, Analysis.post_id==Post.id)                .filter(Analysis.id==None).order_by(Post.created_at.desc()).limit(BATCH_LIMIT).all()
        for p in posts:
            data = analyze_text((p.title or "") + "\n" + (p.content or ""))
            a = Analysis(
                post_id=p.id,
                intent=data.get("intent","other"),
                brands=",".join(data.get("brands",[])) if isinstance(data.get("brands"), list) else str(data.get("brands","")),
                pain_points=",".join(data.get("pain_points",[])) if isinstance(data.get("pain_points"), list) else str(data.get("pain_points","")),
                sentiment=data.get("sentiment","neutral"),
                score=float(data.get("score",0) or 0),
            )
            db.add(a); created += 1
        db.commit()
        print(f"✅ Analyzed {created} posts.")
    finally:
        db.close()

if __name__ == "__main__":
    main()
