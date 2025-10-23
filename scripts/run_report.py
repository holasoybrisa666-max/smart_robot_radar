from services.report import build_daily_summary
from services.mail import send_email
from services.db import init_db

def main():
    init_db()
    subject, body, is_html = build_daily_summary()
    print("----- REPORT PREVIEW -----")
    print(subject)
    print("--------------------------")
    # 发送 HTML 邮件
    send_email(subject, body, is_html=is_html)

if __name__ == "__main__":
    main()
