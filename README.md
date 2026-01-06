# AI 编程文章抓取器

一个用于抓取、筛选与排序 **AI / 编程相关**文章的命令行工具（CLI）。

## 你需要先知道的事

- **内置多源抓取器**：Hacker News / Reddit / 机器之心（RSS）
- **默认行为**：当前 `main.py` 只启用 **机器之心** 抓取（见 `AINewsCrawler.crawl_all_sources()`）
- **可扩展**：按 README 的指引改几行代码即可同时启用 HN/Reddit

## 功能特性

- **智能筛选**：基于关键词计算 AI 相关性得分并筛选
- **多维度排序**：热门度 / 评论数 / 分数 / 时间 / AI 相关性 / 综合排序
- **分类标注**：自动标注分类（LLM/Chatbot、NLP、CV 等）

## 快速开始

### 1) 安装

```bash
git clone <repository-url>
cd news-crawl
python3 -m venv venv
source venv/bin/activate  # Windows: venv\Scripts\activate
pip install -r requirements.txt
```

### 2) 运行（默认只抓取机器之心）

```bash
python main.py
```

### 3) 查看当前配置

```bash
python main.py --config-check
```

## 配置

### `.env`（可选）

创建 `.env` 文件并配置以下变量：

```env
# Reddit API 配置（可选，如果不使用 Reddit 可以忽略）
REDDIT_CLIENT_ID=your_reddit_client_id
REDDIT_CLIENT_SECRET=your_reddit_client_secret
REDDIT_USER_AGENT=ai_news_crawler/1.0

# 抓取配置（可选，使用默认值）
MAX_ARTICLES_PER_SOURCE=50
REQUEST_DELAY=1
```

### Reddit 凭证（仅在启用 Reddit 抓取时需要）

1. 打开 `https://www.reddit.com/prefs/apps`
2. 点击 “create another app...”
3. 选择 “script”
4. 复制 **Client ID** 与 **Client Secret** 到 `.env`

## 使用方法

### 命令行参数一览

| 参数 | 说明 | 默认值 |
|---|---|---|
| `--max-articles` | 每个来源最多抓取数量 | `100` |
| `--display-limit` | 最终展示数量 | `20` |
| `--sort-by` | 排序方式（见下表） | `combined` |
| `--config-check` | 打印配置并退出 | 关闭 |

### 排序方式一览

| 值 | 含义 |
|---|---|
| `popularity` | 热门度 |
| `comments` | 评论数 |
| `score` | 分数 |
| `ai_relevance` | AI 相关性 |
| `time` | 时间 |
| `combined` | 综合（默认） |

### 示例

```bash
# 每个来源最多抓 20 篇，展示前 10 篇，按 AI 相关性排序
python main.py --max-articles 20 --display-limit 10 --sort-by ai_relevance
```

## 启用其他来源（Hacker News / Reddit）

当前版本的 `main.py` 在 `AINewsCrawler.crawl_all_sources()` 中 **只抓取机器之心**。如果你希望同时抓取 Hacker News 和 Reddit，可以将该方法改为调用对应抓取器，例如：

```python
# main.py / AINewsCrawler.crawl_all_sources
hn_articles = self.hn_scraper.scrape_articles(max_articles_per_source)
reddit_articles = self.reddit_scraper.scrape_articles(max_articles_per_source)
mh_articles = self.machine_heart_scraper.scrape_articles(max_articles_per_source)

all_articles.extend(hn_articles)
all_articles.extend(reddit_articles)
all_articles.extend(mh_articles)
```

提示：
- Reddit 抓取需要配置 `.env` 中的 `REDDIT_CLIENT_ID / REDDIT_CLIENT_SECRET`，否则会提示未连接并跳过。
- 机器之心使用 RSS，不需要额外凭证。

## 项目结构

```
news-crawl/
├── main.py                    # 主程序入口
├── scrapers/                  # 抓取器模块
│   ├── hacker_news_scraper.py    # Hacker News 抓取器
│   ├── reddit_scraper.py         # Reddit 抓取器
│   └── machine_heart_scraper.py  # 机器之心抓取器（RSS）
├── filters/                   # 筛选模块
│   └── ai_content_filter.py      # AI 内容筛选器
├── utils/                     # 工具模块
│   ├── config.py                 # 配置管理（关键词/子版块等）
│   └── sorter.py                 # 文章排序器 + 输出格式化
└── .env                       # 环境变量配置（需要创建，勿提交）
```

## 数据来源

### Hacker News
- 使用 Hacker News 官方 API
- 抓取热门和最新文章
- 无需 API 密钥

### Reddit
- 使用 PRAW (Python Reddit API Wrapper)
- 支持多个子版块：programming, MachineLearning, artificial, learnpython 等
- 需要 Reddit API 凭证

### 机器之心
- 使用 RSS feed 抓取
- 自动解析文章标题、链接、发布时间等信息
- 无需 API 密钥

## 配置说明

### AI 关键词

程序会自动识别包含以下关键词的文章：
- AI、机器学习、深度学习、神经网络
- ChatGPT、Claude、Copilot、Gemini
- LLM、大语言模型
- TensorFlow、PyTorch、scikit-learn
- 编程、软件开发、代码生成
- 等等...

可以在 `utils/config.py` 中自定义关键词列表。

### Reddit 子版块

默认监控的子版块：
- programming
- MachineLearning
- artificial
- learnpython
- learnprogramming
- Python
- devops

可以在 `utils/config.py` 中自定义子版块列表。

## 输出示例（节选）

```
============================================================
AI 编程文章抓取器
============================================================
配置: 每个来源最多 100 篇文章，显示前 20 篇
排序方式: combined
============================================================

开始抓取文章...
正在抓取机器之心...
机器之心: 抓取了 12 篇文章
总共抓取了 12 篇文章
正在筛选 AI 相关文章...
筛选出 2 篇 AI 相关文章
正在按 combined 排序文章...

============================================================
AI 编程热门文章排行
============================================================

1. [机器之心] 生成式AI赋能需求工程：一场正在发生的变革
   评论数: 0 | 热门度: 0 | AI相关性: 1.5
   链接: https://www.jiqizhixin.com/articles/2025-11-27-11
   分类: General AI

2. [机器之心] 聚焦AI青年成长｜2025浦东国际人才港论坛...
   评论数: 0 | 热门度: 0 | AI相关性: 1.5
   链接: https://www.jiqizhixin.com/articles/2025-11-27-10
   分类: General AI

抓取完成！用时: 1.37 秒
总文章数: 12
AI 相关文章数: 2
```

## 注意事项

1. **Reddit 连接失败**：若未配置 `.env` 或凭证无效，会提示 “Reddit 未连接”，并跳过 Reddit 抓取（不影响机器之心）。
2. **网络问题**：抓取失败大多与网络/超时有关，可适当增大 `REQUEST_DELAY`，或稍后重试。
3. **敏感信息**：`.env` 可能包含密钥，不要提交到版本控制系统。
4. **抓取频率**：请遵守目标网站的使用条款，避免过于频繁请求。

## 依赖库

- `requests` - HTTP 请求库
- `beautifulsoup4` - HTML 解析库
- `praw` - Reddit API 客户端
- `python-dotenv` - 环境变量管理
- `feedparser` - RSS feed 解析库

## 许可证

MIT License

## 贡献

欢迎提交 Issue 和 Pull Request！

## 更新日志

### v1.0.0
- 支持 Hacker News 文章抓取
- 支持 Reddit 文章抓取
- 支持机器之心 RSS feed 抓取
- AI 内容智能筛选
- 多维度排序功能

