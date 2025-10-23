import os
from flask import Flask, render_template
from dotenv import load_dotenv
from services.db import SessionLocal, init_db
from services.models import Post, Analysis
from sqlalchemy import func

load_dotenv()

app = Flask(__name__)
app.secret_key = os.getenv("SECRET_KEY","change-me")

@app.route("/")
def dashboard():
    db = SessionLocal()
    try:
        counts = {
            "posts": db.query(func.count(Post.id)).scalar() or 0,
            "analyses": db.query(func.count(Analysis.id)).scalar() or 0,
        }
        latest = db.query(Post).order_by(Post.created_at.desc()).limit(20).all()
        return render_template("dashboard.html", counts=counts, posts=latest)
    finally:
        db.close()

if __name__ == "__main__":
    init_db()
    app.run(host="0.0.0.0", port=int(os.getenv("PORT","5000")), debug=True)
