# Smart Robot Radar

作者：Brisa Liu  
邮箱：holasoybrisa666@gmail.com  

本项目是一个基于 Flask + PostgreSQL + OpenAI 的智能分析系统，用于自动抓取 Reddit 平台上的家电讨论数据（以智能吸尘器为例），分析用户意图、品牌热度和市场情绪，并通过邮件自动生成日报报告。

---

## 一、项目简介

Smart Robot Radar 能够自动执行以下任务：

1. 从 Reddit 实时抓取目标关键词相关帖子  
2. 存储原始数据到 PostgreSQL 数据库  
3. 使用 OpenAI 模型分析用户意图与情绪  
4. 自动生成每日市场摘要报告  
5. 通过邮件发送可读性强的日报  
6. 提供本地网页仪表盘查看分析结果

---

## 二、技术栈

- 后端框架：Flask  
- 数据库：PostgreSQL  
- AI 模型：OpenAI API  
- 数据可视化：Plotly + HTML 模板  
- 任务调度：Python 脚本定时执行  
- 邮件发送：Gmail SMTP  

---

## 三、项目结构

![项目文件结构](screenshoot/project_directory_structure.png)

---

## 四、数据库截图

![PostgreSQL 查询结果](screenshoot/pgadmin_query_results.png)

---

## 五、邮件日报展示

![邮件日报简版](screenshoot/email_summary_basic.png)
![邮件日报完整版](screenshoot/email_summary_with_dashboard.png)

---

## 六、网页仪表盘

![Web 仪表盘界面](screenshoot/web_dashboard_latest_posts.png)

---

## 七、数据来源示例

![Reddit 帖子示例](screenshoot/reddit_post_example.png)

---

## 八、后台运行截图

![VS Code 后台运行](screenshoot/vscode_backend_run.png)

---

## 九、部署方式

1. 安装依赖：
   ```bash
   pip install -r requirements.txt
   ```
2. 创建 `.env` 文件并配置数据库、API 密钥  
3. 初始化数据库：
   ```bash
   python -m scripts.run_fetch
   ```
4. 启动 Flask 服务：
   ```bash
   python app.py
   ```
5. 打开浏览器访问：
   ```bash
   http://127.0.0.1:5000
   ```

---

## 十、项目成果

- 自动抓取并分析 400+ Reddit 帖子  
- 自动生成日报并附带仪表盘链接  
- AI 生成市场洞察与品牌趋势分析  

---

## 十一、版权与说明

本项目仅用于学习与研究目的。所有抓取内容均来自 Reddit 公开数据，无任何私人信息采集行为。  
作者：Brisa Liu  
邮箱：holasoybrisa666@gmail.com
