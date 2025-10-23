# services/report.py 里替换整个 build_daily_summary()

import os
from sqlalchemy import func, select, desc
from dotenv import load_dotenv
from openai import OpenAI
from .db import SessionLocal
from .models import Post, Analysis
from .mail import plot_pie   # 或者: from .charts import plot_pie

load_dotenv()

def _ai_summary(intents: dict, top_brands: dict) -> str:
    api_key = os.getenv("OPENAI_API_KEY")
    if not api_key:
        return "(AI summary unavailable: missing OPENAI_API_KEY)"
    try:
        client = OpenAI(api_key=api_key)
        prompt = (
            "Analyze the following smart vacuum market data and return 3–5 concise sentences "
            "about market sentiment and trends, followed by 2 actionable recommendations.\n"
            f"Intents: {intents}\n"
            f"Top Brands: {top_brands}\n"
        )
        resp = client.chat.completions.create(
            model=os.getenv("OPENAI_MODEL", "gpt-4o-mini"),
            messages=[
                {"role": "system", "content": "You are a market analyst for smart home devices."},
                {"role": "user", "content": prompt},
            ],
            temperature=0.4,
        )
        return resp.choices[0].message.content.strip()
    except Exception as e:
        return f"(AI summary unavailable: {e})"

def build_daily_summary():
    """
    汇总数据库 → 生成图表（base64）→ GPT 洞察 → 组装 HTML 邮件
    返回: (subject, body_html, True)
    """
    db = SessionLocal()
    try:
        total_posts = db.query(func.count(Post.id)).scalar() or 0
        total_analyses = db.query(func.count(Analysis.id)).scalar() or 0

        intents = dict(
            db.execute(
                select(Analysis.intent, func.count()).group_by(Analysis.intent)
            ).all()
        )

        top_brands = dict(
            db.execute(
                select(Analysis.brands, func.count())
                .where(Analysis.brands != "")
                .group_by(Analysis.brands)
                .order_by(desc(func.count()))
                .limit(8)
            ).all()
        )

        # 图表生成（可能为空）
        intent_chart_b64 = plot_pie(intents, "Intent Distribution")
        brand_chart_b64  = plot_pie(top_brands, "Top Brands")

        # GPT 市场洞察
        ai_text = _ai_summary(intents, top_brands)

        # 仪表盘链接（可在 .env 里配置覆盖）
        dashboard_url = os.getenv("DASHBOARD_URL", "http://192.168.254.106:5000")

        subject = "[AI Radar] Smart Vacuum Trends — Daily Summary"
        body_parts = [
            "<h2>Smart Vacuum Daily Summary</h2>",
            f"<p><b>Total posts:</b> {total_posts}<br><b>Analyzed:</b> {total_analyses}</p>",
            "<h3>📊 Live Dashboard</h3>",
            f'<p>Interactive charts & full data: '
            f'<a href="{dashboard_url}" target="_blank">{dashboard_url}</a></p>',
            "<h3>Intent Distribution</h3>",
        ]

        # 图表 + 链接 fallback（图表被邮箱拦截时至少能点链接）
        if intent_chart_b64:
            body_parts.append(f'<img src="data:image/png;base64,{intent_chart_b64}" width="360"/>')
        else:
            body_parts.append(f'<p><a href="{dashboard_url}" target="_blank">View Chart Online</a></p>')

        body_parts.append("<h3>Top Brands</h3>")
        if brand_chart_b64:
            body_parts.append(f'<img src="data:image/png;base64,{brand_chart_b64}" width="360"/>')
        else:
            body_parts.append(f'<p><a href="{dashboard_url}" target="_blank">View Chart Online</a></p>')

        body_parts.append("<h3>AI Market Insights</h3>")
        body_parts.append(f"<p>{ai_text}</p>")
        body_parts.append('<p style="color:#888"><i>Generated automatically by Smart Robot Radar 🤖</i></p>')

        body_html = "\n".join(body_parts)
        return subject, body_html, True
    finally:
        db.close()

