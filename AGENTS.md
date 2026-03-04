# AGENTS.md

本文件为 AI 编程助手提供关于此代码库的关键信息。

## 项目概述

这是一个用 Python 编写的 AI 新闻抓取与过滤命令行工具，支持从多个来源（机器之心 RSS、Hacker News、Reddit）抓取 AI 相关文章，并根据相关性评分进行筛选和排序输出。

## 目录结构

```
/workspace/
├── main.py                        # 主入口，AINewsCrawler 类 + CLI 参数解析
├── requirements.txt               # Python 依赖声明
├── README.md                      # 项目文档（中文）
├── scrapers/                      # 数据抓取模块
│   ├── hacker_news_scraper.py     # Hacker News 官方 API 抓取器
│   ├── reddit_scraper.py          # Reddit PRAW 抓取器
│   └── machine_heart_scraper.py  # 机器之心 RSS Feed 抓取器
├── filters/
│   └── ai_content_filter.py      # AI 内容相关性打分与分类筛选器
└── utils/
    ├── config.py                  # 配置管理（从 .env 读取，含关键词列表）
    └── sorter.py                  # 文章多维度排序器 + 格式化输出
```

## 环境配置

安装依赖：

```bash
pip install -r requirements.txt
```

可选：在项目根目录创建 `.env` 文件，配置 Reddit API 凭证（不配置则跳过 Reddit 抓取）：

```
REDDIT_CLIENT_ID=your_client_id
REDDIT_CLIENT_SECRET=your_client_secret
```

## 运行命令

```bash
# 使用默认参数运行
python main.py

# 指定最大抓取数量和显示数量
python main.py --max-articles 50 --display-limit 10

# 指定排序方式
python main.py --sort-by ai_relevance

# 检查当前配置
python main.py --config-check
```

`--sort-by` 支持的值：`popularity`、`comments`、`score`、`ai_relevance`、`time`、`combined`（默认）。

## 重要注意事项

- 当前 `main.py` 的 `crawl_all_sources` 方法中，Hacker News 和 Reddit 的抓取代码已被注释掉，**实际只抓取机器之心 RSS Feed**。如需启用其他来源，请取消相应注释。
- 项目无测试套件，无 lint 配置，无 CI/CD 流程。
- `.env` 文件已被 `.gitignore` 排除，请勿将 API 凭证提交到版本控制。

## 技术栈

| 依赖 | 用途 |
|------|------|
| `requests` | HTTP 请求 |
| `beautifulsoup4` | HTML 解析 |
| `praw` | Reddit API 客户端 |
| `python-dotenv` | `.env` 环境变量加载 |
| `feedparser` | RSS Feed 解析 |
