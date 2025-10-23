# Smart Robot Radar

Author: Brisa Liu  
Email: holasoybrisa666@gmail.com  

Smart Robot Radar is an AI-powered market analysis system built with Flask, PostgreSQL, and OpenAI API.  
It automatically scrapes Reddit discussions (focused on smart vacuum appliances), analyzes user intents and brand trends, and delivers daily summary reports via email with interactive dashboard links.

---

## 1. Overview

1. Scrape posts from Reddit in real time  
2. Store raw data into PostgreSQL  
3. Use OpenAI models to analyze sentiment and user intent  
4. Generate daily market reports automatically  
5. Send formatted summaries by email  
6. Provide a local web dashboard for visualization

---

## 2. Tech Stack

- Backend Framework: Flask  
- Database: PostgreSQL  
- AI Model: OpenAI API  
- Visualization: Plotly + HTML Templates  
- Automation: Python Scripts  
- Email Service: Gmail SMTP  

---

## 3. Project Structure

![Project Directory](screenshoot/project_directory_structure.png)

---

## 4. Database View

![PostgreSQL Query Results](screenshoot/pgadmin_query_results.png)

---

## 5. Email Reports

![Email Summary Basic](screenshoot/email_summary_basic.png)
![Email Summary Full](screenshoot/email_summary_with_dashboard.png)

---

## 6. Web Dashboard

![Web Dashboard](screenshoot/web_dashboard_latest_posts.png)

---

## 7. Data Source Example

![Reddit Example Post](screenshoot/reddit_post_example.png)

---

## 8. Backend Execution

![VS Code Backend Run](screenshoot/vscode_backend_run.png)

---

## 9. Deployment

```bash
pip install -r requirements.txt
python -m scripts.run_fetch
python app.py
```

Visit:  
http://127.0.0.1:5000

---

## 10. Results

- Fetched and analyzed 400+ Reddit posts  
- Automated report generation and email delivery  
- AI-generated market insights and brand trend analysis  

---

## 11. Disclaimer

This project is for educational and research purposes only.  
All collected data are from public Reddit sources and contain no private information.  
Author: Brisa Liu  
Email: holasoybrisa666@gmail.com
