import os
import smtplib
import base64
import matplotlib.pyplot as plt
from io import BytesIO
from email.mime.text import MIMEText
from email.utils import formataddr
from dotenv import load_dotenv

load_dotenv()

# =============== 图表绘制函数 ====================
def plot_pie(data: dict, title: str):
    """将字典数据绘制成饼图并返回base64图片字符串"""
    if not data:
        return ""
    fig, ax = plt.subplots(figsize=(4, 4))
    ax.pie(data.values(), labels=data.keys(), autopct='%1.1f%%', startangle=90)
    ax.set_title(title)
    buf = BytesIO()
    plt.savefig(buf, format="png", bbox_inches="tight")
    plt.close(fig)
    buf.seek(0)
    return base64.b64encode(buf.read()).decode("utf-8")

# =============== 邮件发送函数 ====================
def send_email(subject: str, body: str, is_html: bool = False) -> bool:
    """发送邮件，可支持HTML格式"""
    host = os.getenv("SMTP_HOST", "smtp.gmail.com")
    port = int(os.getenv("SMTP_PORT", "587"))
    user = os.getenv("SMTP_USER")
    pwd = os.getenv("SMTP_PASS")
    mail_from = os.getenv("MAIL_FROM", f"Market Radar <{user}>")
    mail_to = os.getenv("MAIL_TO", user)

    if not (user and pwd and mail_to):
        print("⚠️ Missing SMTP settings, skip sending.")
        return False

    # 邮件内容
    msg = MIMEText(body, "html" if is_html else "plain", "utf-8")
    from_name = mail_from.split("<")[0].strip()
    from_email = mail_from.split("<")[-1].strip(" >")
    msg["From"] = formataddr((from_name, from_email))
    msg["To"] = mail_to
    msg["Subject"] = subject

    try:
        with smtplib.SMTP(host, port) as server:
            server.starttls()
            server.login(user, pwd)
            server.sendmail(from_email, [mail_to], msg.as_string())
        print(f"✅ Email sent to {mail_to}")
        return True
    except Exception as e:
        print("❌ Email send failed:", e)
        return False

