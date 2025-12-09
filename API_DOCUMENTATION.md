# API 文档

本文档详细说明了 AI 编程文章抓取器的所有公共 API、函数和组件。

## 目录

- [主模块](#主模块)
- [抓取器模块](#抓取器模块)
- [筛选模块](#筛选模块)
- [工具模块](#工具模块)

---

## 主模块

### `AINewsCrawler`

AI 新闻抓取器主类，负责协调各个模块完成文章抓取、筛选和排序。

#### 方法

##### `__init__(self)`

初始化抓取器，创建所有必要的组件实例。

**参数**: 无

**返回**: `None`

**示例**:
```python
from main import AINewsCrawler

crawler = AINewsCrawler()
```

---

##### `crawl_all_sources(self, max_articles_per_source: int = None) -> List[Dict]`

从所有配置的来源抓取文章。

**参数**:
- `max_articles_per_source` (int, 可选): 每个来源最多抓取的文章数量。如果为 `None`，使用配置中的默认值。

**返回**: `List[Dict]` - 文章列表，每个文章是一个字典，包含以下字段：
- `id`: 文章唯一标识符
- `title`: 文章标题
- `url`: 文章链接
- `score`: 文章评分（如果有）
- `comment_count`: 评论数
- `author`: 作者
- `time`: 发布时间戳
- `source`: 来源名称
- `text`: 文章正文内容（如果有）

**示例**:
```python
crawler = AINewsCrawler()
articles = crawler.crawl_all_sources(max_articles_per_source=50)
print(f"抓取了 {len(articles)} 篇文章")
```

---

##### `filter_and_process_articles(self, articles: List[Dict]) -> List[Dict]`

筛选 AI 相关文章并为文章添加分类标签。

**参数**:
- `articles` (List[Dict]): 待筛选的文章列表

**返回**: `List[Dict]` - 筛选后的文章列表，每篇文章包含：
- 原有字段
- `ai_score`: AI 相关性得分
- `category`: AI 相关分类标签

**示例**:
```python
crawler = AINewsCrawler()
articles = crawler.crawl_all_sources()
filtered = crawler.filter_and_process_articles(articles)
for article in filtered:
    print(f"{article['title']} - AI得分: {article['ai_score']}, 分类: {article['category']}")
```

---

##### `sort_and_display_articles(self, articles: List[Dict], limit: int = 20, sort_by: str = 'combined')`

对文章进行排序并格式化显示。

**参数**:
- `articles` (List[Dict]): 待排序的文章列表
- `limit` (int, 可选): 显示的文章数量，默认为 20
- `sort_by` (str, 可选): 排序方式，可选值：
  - `'popularity'`: 按热门度排序
  - `'comments'`: 按评论数排序
  - `'score'`: 按评分排序
  - `'ai_relevance'`: 按 AI 相关性排序
  - `'time'`: 按时间排序
  - `'combined'`: 综合排序（默认）

**返回**: `List[Dict]` - 排序后的前 N 篇文章

**示例**:
```python
crawler = AINewsCrawler()
articles = crawler.crawl_all_sources()
filtered = crawler.filter_and_process_articles(articles)
top_articles = crawler.sort_and_display_articles(
    filtered, 
    limit=10, 
    sort_by='ai_relevance'
)
```

---

##### `run(self, max_articles: int = 100, display_limit: int = 20, sort_by: str = 'combined')`

运行完整的抓取流程：抓取 → 筛选 → 排序 → 显示。

**参数**:
- `max_articles` (int, 可选): 每个来源最多抓取的文章数量，默认为 100
- `display_limit` (int, 可选): 显示的文章数量，默认为 20
- `sort_by` (str, 可选): 排序方式，默认为 `'combined'`

**返回**: `None`

**示例**:
```python
crawler = AINewsCrawler()
crawler.run(
    max_articles=50,
    display_limit=10,
    sort_by='popularity'
)
```

---

### `main()`

命令行入口函数，解析命令行参数并运行抓取器。

**参数**: 无（通过命令行参数传递）

**命令行参数**:
- `--max-articles` (int, 可选): 每个来源最多抓取的文章数量，默认为 100
- `--display-limit` (int, 可选): 显示的文章数量，默认为 20
- `--sort-by` (str, 可选): 排序方式，可选值：
  - `'popularity'`: 按热门度排序
  - `'comments'`: 按评论数排序
  - `'score'`: 按评分排序
  - `'ai_relevance'`: 按 AI 相关性排序
  - `'time'`: 按时间排序
  - `'combined'`: 综合排序（默认）
- `--config-check`: 检查配置文件，显示当前配置信息

**返回**: `None`

**示例**:
```bash
# 基本使用
python main.py

# 指定参数
python main.py --max-articles 50 --display-limit 10 --sort-by ai_relevance

# 检查配置
python main.py --config-check
```

**注意**: 此函数是程序的入口点，通常通过命令行调用。

---

## 抓取器模块

### `HackerNewsScraper`

Hacker News 文章抓取器，使用官方 API 抓取文章。

#### 方法

##### `__init__(self)`

初始化 Hacker News 抓取器。

**参数**: 无

**返回**: `None`

**示例**:
```python
from scrapers.hacker_news_scraper import HackerNewsScraper

scraper = HackerNewsScraper()
```

---

##### `get_top_stories(self, limit: int = 30) -> List[int]`

获取热门故事 ID 列表。

**参数**:
- `limit` (int, 可选): 返回的故事数量，默认为 30

**返回**: `List[int]` - 故事 ID 列表

**示例**:
```python
scraper = HackerNewsScraper()
story_ids = scraper.get_top_stories(limit=50)
print(f"获取了 {len(story_ids)} 个热门故事 ID")
```

---

##### `get_new_stories(self, limit: int = 30) -> List[int]`

获取最新故事 ID 列表。

**参数**:
- `limit` (int, 可选): 返回的故事数量，默认为 30

**返回**: `List[int]` - 故事 ID 列表

**示例**:
```python
scraper = HackerNewsScraper()
story_ids = scraper.get_new_stories(limit=50)
```

---

##### `get_story_details(self, story_id: int) -> Optional[Dict]`

获取指定故事的详细信息。

**参数**:
- `story_id` (int): Hacker News 故事 ID

**返回**: `Optional[Dict]` - 故事详情字典，包含以下字段：
- `title`: 标题
- `url`: 链接
- `score`: 评分
- `descendants`: 评论数
- `by`: 作者
- `time`: 时间戳
- 其他 Hacker News API 返回的字段

如果获取失败，返回 `None`。

**示例**:
```python
scraper = HackerNewsScraper()
story = scraper.get_story_details(12345678)
if story:
    print(f"标题: {story.get('title')}")
    print(f"评分: {story.get('score')}")
```

---

##### `get_article_text(self, url: str) -> str`

获取文章正文内容（简单实现）。

**参数**:
- `url` (str): 文章 URL

**返回**: `str` - 文章正文 HTML 内容（原始文本）

**示例**:
```python
scraper = HackerNewsScraper()
text = scraper.get_article_text("https://example.com/article")
```

---

##### `scrape_articles(self, max_articles: int = None) -> List[Dict]`

抓取文章列表。

**参数**:
- `max_articles` (int, 可选): 最多抓取的文章数量。如果为 `None`，使用配置中的默认值。

**返回**: `List[Dict]` - 文章列表，每个文章包含：
- `id`: 故事 ID
- `title`: 标题
- `url`: 链接
- `score`: 评分
- `comment_count`: 评论数
- `author`: 作者
- `time`: 时间戳
- `source`: 固定为 `'Hacker News'`
- `hn_link`: Hacker News 讨论链接
- `text`: 文章正文内容

**示例**:
```python
scraper = HackerNewsScraper()
articles = scraper.scrape_articles(max_articles=20)
for article in articles:
    print(f"{article['title']} - {article['score']} 分")
```

---

### `RedditScraper`

Reddit 文章抓取器，使用 PRAW 库抓取 Reddit 帖子。

#### 方法

##### `__init__(self)`

初始化 Reddit 抓取器，尝试连接到 Reddit API。

**参数**: 无

**返回**: `None`

**注意**: 需要配置 Reddit API 凭证（`REDDIT_CLIENT_ID`、`REDDIT_CLIENT_SECRET`、`REDDIT_USER_AGENT`）

**示例**:
```python
from scrapers.reddit_scraper import RedditScraper

scraper = RedditScraper()
```

---

##### `is_connected(self) -> bool`

检查是否已成功连接到 Reddit API。

**参数**: 无

**返回**: `bool` - 如果已连接返回 `True`，否则返回 `False`

**示例**:
```python
scraper = RedditScraper()
if scraper.is_connected():
    print("Reddit 连接成功")
else:
    print("Reddit 连接失败，请检查配置")
```

---

##### `get_subreddit_posts(self, subreddit_name: str, limit: int = 10, sort: str = 'hot') -> List[Dict]`

获取指定子版块的帖子列表。

**参数**:
- `subreddit_name` (str): 子版块名称（不含 `r/` 前缀）
- `limit` (int, 可选): 返回的帖子数量，默认为 10
- `sort` (str, 可选): 排序方式，可选值：
  - `'hot'`: 热门（默认）
  - `'new'`: 最新
  - `'top'`: 热门（本周）

**返回**: `List[Dict]` - 帖子列表，每个帖子包含：
- `id`: 帖子 ID
- `title`: 标题
- `url`: 链接
- `score`: 评分
- `comment_count`: 评论数
- `author`: 作者
- `time`: 发布时间戳
- `source`: 来源（格式：`'Reddit/r/{subreddit_name}'`）
- `permalink`: Reddit 讨论链接
- `selftext`: 自文本内容（如果是自文本帖子）
- `flair`: 标签文本
- `subreddit`: 子版块名称
- `text`: 文本内容

**示例**:
```python
scraper = RedditScraper()
if scraper.is_connected():
    posts = scraper.get_subreddit_posts('MachineLearning', limit=20, sort='hot')
    for post in posts:
        print(f"{post['title']} - {post['score']} 分，{post['comment_count']} 评论")
```

---

##### `scrape_articles(self, max_articles: int = None) -> List[Dict]`

从配置的多个子版块抓取文章。

**参数**:
- `max_articles` (int, 可选): 总共最多抓取的文章数量。如果为 `None`，使用配置中的默认值。

**返回**: `List[Dict]` - 文章列表（格式同 `get_subreddit_posts`）

**注意**: 文章会平均分配到各个配置的子版块中。

**示例**:
```python
scraper = RedditScraper()
if scraper.is_connected():
    articles = scraper.scrape_articles(max_articles=50)
    print(f"从 Reddit 抓取了 {len(articles)} 篇文章")
```

---

##### `search_posts(self, query: str, limit: int = 20) -> List[Dict]`

在配置的子版块中搜索帖子。

**参数**:
- `query` (str): 搜索关键词
- `limit` (int, 可选): 返回的帖子数量，默认为 20

**返回**: `List[Dict]` - 搜索结果列表（格式同 `get_subreddit_posts`）

**注意**: 搜索范围限制在配置的子版块中，时间范围为本周。

**示例**:
```python
scraper = RedditScraper()
if scraper.is_connected():
    results = scraper.search_posts('ChatGPT', limit=10)
    for post in results:
        print(f"{post['title']} - r/{post['subreddit']}")
```

---

### `MachineHeartScraper`

机器之心文章抓取器，通过 RSS feed 抓取文章。

#### 方法

##### `__init__(self)`

初始化机器之心抓取器。

**参数**: 无

**返回**: `None`

**示例**:
```python
from scrapers.machine_heart_scraper import MachineHeartScraper

scraper = MachineHeartScraper()
```

---

##### `parse_rss_feed(self, max_articles: int) -> List[Dict]`

解析 RSS feed 获取文章列表。

**参数**:
- `max_articles` (int): 最多解析的文章数量

**返回**: `List[Dict]` - 文章列表，每个文章包含：
- `id`: 文章唯一标识符
- `title`: 标题
- `url`: 链接
- `score`: 固定为 0（RSS feed 通常没有评分）
- `comment_count`: 固定为 0（RSS feed 通常没有评论数）
- `author`: 作者（默认为 `'机器之心'`）
- `time`: 发布时间戳
- `source`: 固定为 `'机器之心'`
- `text`: 空字符串

**示例**:
```python
scraper = MachineHeartScraper()
articles = scraper.parse_rss_feed(max_articles=30)
for article in articles:
    print(f"{article['title']} - {article['url']}")
```

---

##### `scrape_articles(self, max_articles: int = None) -> List[Dict]`

抓取文章列表。

**参数**:
- `max_articles` (int, 可选): 最多抓取的文章数量。如果为 `None`，使用配置中的默认值。

**返回**: `List[Dict]` - 文章列表（格式同 `parse_rss_feed`）

**示例**:
```python
scraper = MachineHeartScraper()
articles = scraper.scrape_articles(max_articles=20)
print(f"从机器之心抓取了 {len(articles)} 篇文章")
```

---

## 筛选模块

### `AIContentFilter`

AI 内容筛选器，用于识别和筛选 AI 相关的文章。

#### 方法

##### `__init__(self)`

初始化 AI 内容筛选器，加载 AI 关键词和配置。

**参数**: 无

**返回**: `None`

**示例**:
```python
from filters.ai_content_filter import AIContentFilter

filter_obj = AIContentFilter()
```

---

##### `is_ai_related(self, article: Dict) -> bool`

判断文章是否与 AI 相关。

**参数**:
- `article` (Dict): 文章字典，至少包含 `title` 字段

**返回**: `bool` - 如果文章与 AI 相关返回 `True`，否则返回 `False`

**示例**:
```python
filter_obj = AIContentFilter()
article = {
    'title': 'ChatGPT 在编程中的应用',
    'text': '本文介绍如何使用 ChatGPT 辅助编程...'
}
if filter_obj.is_ai_related(article):
    print("这是一篇 AI 相关文章")
```

---

##### `calculate_ai_score(self, article: Dict) -> float`

计算文章的 AI 相关性得分。

**参数**:
- `article` (Dict): 文章字典，可包含以下字段：
  - `title`: 标题（权重 1.5）
  - `text` 或 `selftext`: 正文内容（权重 1.0）
  - `flair`: 标签（仅 Reddit，权重 2.0）
  - `subreddit`: 子版块名称（仅 Reddit，权重 1.5）

**返回**: `float` - AI 相关性得分，分数越高表示相关性越强

**得分计算规则**:
- 标题中的关键词权重为 1.5
- 正文中的关键词权重为 1.0
- 高权重关键词（如 'AI'、'ChatGPT'）会获得额外权重
- Reddit 的 AI 相关标签和子版块会获得额外加分

**示例**:
```python
filter_obj = AIContentFilter()
article = {
    'title': '深度学习在计算机视觉中的应用',
    'text': '本文介绍深度学习、神经网络等技术...'
}
score = filter_obj.calculate_ai_score(article)
print(f"AI 相关性得分: {score}")
```

---

##### `filter_articles(self, articles: List[Dict], min_score: float = 1.0) -> List[Dict]`

筛选 AI 相关文章。

**参数**:
- `articles` (List[Dict]): 待筛选的文章列表
- `min_score` (float, 可选): 最低 AI 相关性得分，默认为 1.0

**返回**: `List[Dict]` - 筛选后的文章列表，每篇文章会添加 `ai_score` 字段

**示例**:
```python
filter_obj = AIContentFilter()
articles = [
    {'title': 'ChatGPT 使用指南'},
    {'title': '今天的天气真好'}
]
filtered = filter_obj.filter_articles(articles, min_score=1.0)
print(f"筛选出 {len(filtered)} 篇 AI 相关文章")
```

---

##### `get_keyword_matches(self, text: str) -> Set[str]`

获取文本中匹配的 AI 关键词。

**参数**:
- `text` (str): 待检查的文本

**返回**: `Set[str]` - 匹配的关键词集合（小写）

**示例**:
```python
filter_obj = AIContentFilter()
text = "这篇文章介绍 ChatGPT 和机器学习"
matches = filter_obj.get_keyword_matches(text)
print(f"匹配的关键词: {matches}")
# 输出: {'chatgpt', 'machine learning'}
```

---

##### `categorize_article(self, article: Dict) -> str`

对文章进行分类，返回 AI 相关分类标签。

**参数**:
- `article` (Dict): 文章字典，应包含 `title` 和 `text`（或 `selftext`）字段

**返回**: `str` - 分类标签，可能的值：
- `'LLM/Chatbot'`: 大语言模型/聊天机器人
- `'Machine Learning'`: 机器学习
- `'Deep Learning'`: 深度学习
- `'Computer Vision'`: 计算机视觉
- `'NLP'`: 自然语言处理
- `'AI Tools'`: AI 工具
- `'AI Research'`: AI 研究
- `'General AI'`: 通用 AI（默认）

**示例**:
```python
filter_obj = AIContentFilter()
article = {
    'title': '使用 PyTorch 训练神经网络',
    'text': '本文介绍如何使用 PyTorch 框架...'
}
category = filter_obj.categorize_article(article)
print(f"文章分类: {category}")
# 输出: Deep Learning
```

---

## 工具模块

### `Config`

配置管理类，提供全局配置和常量。

#### 类属性

- `REDDIT_CLIENT_ID` (str): Reddit API Client ID（从环境变量读取）
- `REDDIT_CLIENT_SECRET` (str): Reddit API Client Secret（从环境变量读取）
- `REDDIT_USER_AGENT` (str): Reddit API User Agent（默认：`'ai_news_crawler/1.0'`）
- `MAX_ARTICLES_PER_SOURCE` (int): 每个来源最多抓取的文章数量（默认：50）
- `REQUEST_DELAY` (float): 请求延迟时间（秒）（默认：1.0）

#### 类方法

##### `get_ai_keywords(cls) -> List[str]`

获取 AI 关键词列表。

**参数**: 无（类方法）

**返回**: `List[str]` - AI 关键词列表

**示例**:
```python
from utils.config import Config

keywords = Config.get_ai_keywords()
print(f"共有 {len(keywords)} 个 AI 关键词")
```

---

##### `get_subreddits(cls) -> List[str]`

获取 Reddit 子版块列表。

**参数**: 无（类方法）

**返回**: `List[str]` - Reddit 子版块名称列表

**示例**:
```python
from utils.config import Config

subreddits = Config.get_subreddits()
print(f"监控的子版块: {subreddits}")
```

---

### `ArticleSorter`

文章排序器，提供多种排序方法。

#### 静态方法

##### `sort_by_popularity(articles: List[Dict], reverse: bool = True) -> List[Dict]`

按热门度排序（评论数 + 分数 + AI 相关性）。

**参数**:
- `articles` (List[Dict]): 待排序的文章列表
- `reverse` (bool, 可选): 是否降序排列，默认为 `True`

**返回**: `List[Dict]` - 排序后的文章列表

**排序公式**: `popularity = comment_count * 0.6 + score * 0.4 + ai_score * 0.2`

**示例**:
```python
from utils.sorter import ArticleSorter

articles = [
    {'comment_count': 100, 'score': 50, 'ai_score': 2.0},
    {'comment_count': 50, 'score': 100, 'ai_score': 1.5}
]
sorted_articles = ArticleSorter.sort_by_popularity(articles)
```

---

##### `sort_by_comments(articles: List[Dict], reverse: bool = True) -> List[Dict]`

按评论数排序。

**参数**:
- `articles` (List[Dict]): 待排序的文章列表
- `reverse` (bool, 可选): 是否降序排列，默认为 `True`

**返回**: `List[Dict]` - 排序后的文章列表

**示例**:
```python
from utils.sorter import ArticleSorter

sorted_articles = ArticleSorter.sort_by_comments(articles)
```

---

##### `sort_by_score(articles: List[Dict], reverse: bool = True) -> List[Dict]`

按评分排序。

**参数**:
- `articles` (List[Dict]): 待排序的文章列表
- `reverse` (bool, 可选): 是否降序排列，默认为 `True`

**返回**: `List[Dict]` - 排序后的文章列表

**示例**:
```python
from utils.sorter import ArticleSorter

sorted_articles = ArticleSorter.sort_by_score(articles)
```

---

##### `sort_by_ai_relevance(articles: List[Dict], reverse: bool = True) -> List[Dict]`

按 AI 相关性排序。

**参数**:
- `articles` (List[Dict]): 待排序的文章列表
- `reverse` (bool, 可选): 是否降序排列，默认为 `True`

**返回**: `List[Dict]` - 排序后的文章列表

**注意**: 文章需要包含 `ai_score` 字段。

**示例**:
```python
from utils.sorter import ArticleSorter

sorted_articles = ArticleSorter.sort_by_ai_relevance(articles)
```

---

##### `sort_by_time(articles: List[Dict], reverse: bool = True) -> List[Dict]`

按时间排序。

**参数**:
- `articles` (List[Dict]): 待排序的文章列表
- `reverse` (bool, 可选): 是否降序排列（最新在前），默认为 `True`

**返回**: `List[Dict]` - 排序后的文章列表

**注意**: 文章需要包含 `time` 字段（Unix 时间戳）。

**示例**:
```python
from utils.sorter import ArticleSorter

sorted_articles = ArticleSorter.sort_by_time(articles)
```

---

##### `sort_by_combined_score(articles: List[Dict], reverse: bool = True) -> List[Dict]`

按综合分数排序（推荐使用）。

**参数**:
- `articles` (List[Dict]): 待排序的文章列表
- `reverse` (bool, 可选): 是否降序排列，默认为 `True`

**返回**: `List[Dict]` - 排序后的文章列表

**排序公式**: `combined = comment_count * 0.5 + score * 0.3 + ai_score * 0.4 * time_factor`

时间因子：
- 1 周内：1.0
- 1 个月内：0.8
- 3 个月内：0.6
- 更早：0.4

**示例**:
```python
from utils.sorter import ArticleSorter

sorted_articles = ArticleSorter.sort_by_combined_score(articles)
```

---

##### `get_top_articles(articles: List[Dict], limit: int = 20, sort_by: str = 'combined') -> List[Dict]`

获取前 N 篇文章。

**参数**:
- `articles` (List[Dict]): 待排序的文章列表
- `limit` (int, 可选): 返回的文章数量，默认为 20
- `sort_by` (str, 可选): 排序方式，可选值：
  - `'popularity'`: 按热门度排序
  - `'comments'`: 按评论数排序
  - `'score'`: 按评分排序
  - `'ai_relevance'`: 按 AI 相关性排序
  - `'time'`: 按时间排序
  - `'combined'`: 综合排序（默认）

**返回**: `List[Dict]` - 排序后的前 N 篇文章

**示例**:
```python
from utils.sorter import ArticleSorter

top_10 = ArticleSorter.get_top_articles(articles, limit=10, sort_by='ai_relevance')
```

---

### `ArticleOutput`

文章输出格式化类，用于格式化文章显示。

#### 静态方法

##### `format_article_list(articles: List[Dict], show_rank: bool = True) -> str`

格式化文章列表输出。

**参数**:
- `articles` (List[Dict]): 文章列表
- `show_rank` (bool, 可选): 是否显示排名，默认为 `True`

**返回**: `str` - 格式化后的字符串

**输出格式**:
```
============================================================
AI 编程热门文章排行
============================================================

1. [来源] 文章标题
   评论数: X | 热门度: Y | AI相关性: Z
   链接: https://...
   分类: Category
```

**示例**:
```python
from utils.sorter import ArticleOutput

articles = [
    {
        'title': 'ChatGPT 使用指南',
        'source': '机器之心',
        'comment_count': 10,
        'score': 50,
        'ai_score': 2.5,
        'url': 'https://example.com',
        'category': 'LLM/Chatbot'
    }
]
output = ArticleOutput.format_article_list(articles)
print(output)
```

---

##### `format_article_details(article: Dict) -> str`

格式化单篇文章详情。

**参数**:
- `article` (Dict): 文章字典

**返回**: `str` - 格式化后的字符串

**输出格式**:
```
============================================================
文章详情: 文章标题
============================================================
来源: 来源名称
作者: 作者名称
评论数: X
分数: Y
AI相关性: Z
分类: Category
链接: https://...

内容预览:
----------------------------------------
文章正文前 500 字符...
```

**示例**:
```python
from utils.sorter import ArticleOutput

article = {
    'title': 'ChatGPT 使用指南',
    'source': '机器之心',
    'author': '作者名',
    'comment_count': 10,
    'score': 50,
    'ai_score': 2.5,
    'category': 'LLM/Chatbot',
    'url': 'https://example.com',
    'text': '这是一篇关于 ChatGPT 的文章...'
}
output = ArticleOutput.format_article_details(article)
print(output)
```

---

## 完整使用示例

### 示例 1: 基本使用

```python
from main import AINewsCrawler

# 创建抓取器实例
crawler = AINewsCrawler()

# 运行完整流程
crawler.run(
    max_articles=50,
    display_limit=10,
    sort_by='combined'
)
```

### 示例 2: 自定义抓取流程

```python
from main import AINewsCrawler
from scrapers.machine_heart_scraper import MachineHeartScraper
from filters.ai_content_filter import AIContentFilter
from utils.sorter import ArticleSorter

# 1. 抓取文章
scraper = MachineHeartScraper()
articles = scraper.scrape_articles(max_articles=30)

# 2. 筛选 AI 相关文章
filter_obj = AIContentFilter()
filtered = filter_obj.filter_articles(articles, min_score=1.5)

# 3. 添加分类
for article in filtered:
    article['category'] = filter_obj.categorize_article(article)

# 4. 排序
top_articles = ArticleSorter.get_top_articles(
    filtered, 
    limit=5, 
    sort_by='ai_relevance'
)

# 5. 显示结果
for article in top_articles:
    print(f"{article['title']} - {article['category']} (AI得分: {article['ai_score']})")
```

### 示例 3: 使用 Reddit 抓取器

```python
from scrapers.reddit_scraper import RedditScraper

scraper = RedditScraper()

if scraper.is_connected():
    # 获取特定子版块的帖子
    posts = scraper.get_subreddit_posts('MachineLearning', limit=20, sort='hot')
    
    # 搜索帖子
    results = scraper.search_posts('neural network', limit=10)
    
    print(f"抓取了 {len(posts)} 个帖子")
    print(f"搜索到 {len(results)} 个结果")
else:
    print("Reddit 未连接，请检查配置")
```

### 示例 4: 自定义筛选和排序

```python
from filters.ai_content_filter import AIContentFilter
from utils.sorter import ArticleSorter

filter_obj = AIContentFilter()

# 检查单篇文章
article = {
    'title': '深度学习入门教程',
    'text': '本文介绍深度学习和神经网络的基本概念...'
}

if filter_obj.is_ai_related(article):
    score = filter_obj.calculate_ai_score(article)
    category = filter_obj.categorize_article(article)
    matches = filter_obj.get_keyword_matches(article['title'] + ' ' + article['text'])
    
    print(f"AI 得分: {score}")
    print(f"分类: {category}")
    print(f"匹配关键词: {matches}")

# 筛选文章列表
articles = [article] * 10
filtered = filter_obj.filter_articles(articles, min_score=2.0)

# 使用不同的排序方式
by_popularity = ArticleSorter.sort_by_popularity(filtered)
by_ai_score = ArticleSorter.sort_by_ai_relevance(filtered)
by_time = ArticleSorter.sort_by_time(filtered)
```

---

## 数据类型说明

### 文章字典 (`Dict`)

文章字典的标准格式：

```python
{
    'id': str | int,              # 文章唯一标识符
    'title': str,                 # 文章标题
    'url': str,                   # 文章链接
    'score': int,                 # 评分（0 或更高）
    'comment_count': int,         # 评论数（0 或更高）
    'author': str,                # 作者名称
    'time': float,                # Unix 时间戳
    'source': str,                # 来源名称
    'text': str,                  # 文章正文内容（可选）
    'ai_score': float,            # AI 相关性得分（筛选后添加）
    'category': str,              # AI 分类标签（筛选后添加）
    # Reddit 特有字段
    'permalink': str,             # Reddit 讨论链接
    'selftext': str,              # Reddit 自文本内容
    'flair': str,                 # Reddit 标签
    'subreddit': str,             # Reddit 子版块名称
    # Hacker News 特有字段
    'hn_link': str,              # Hacker News 讨论链接
}
```

---

## 错误处理

所有 API 方法在遇到错误时会：

1. **打印错误信息**：使用 `print()` 输出错误信息
2. **返回默认值**：
   - 列表方法返回空列表 `[]`
   - 可选值方法返回 `None`
   - 布尔方法返回 `False`
3. **不抛出异常**：大多数方法会捕获异常并返回默认值

**建议的错误处理方式**:

```python
# 检查返回值
articles = scraper.scrape_articles()
if not articles:
    print("未能抓取到文章")

# 检查连接状态
if not reddit_scraper.is_connected():
    print("Reddit 未连接，跳过抓取")

# 检查可选返回值
story = hn_scraper.get_story_details(story_id)
if story is None:
    print(f"无法获取故事 {story_id} 的详情")
```

---

## 配置说明

### 环境变量

在 `.env` 文件中配置以下变量：

```env
# Reddit API 配置（可选）
REDDIT_CLIENT_ID=your_client_id
REDDIT_CLIENT_SECRET=your_client_secret
REDDIT_USER_AGENT=ai_news_crawler/1.0

# 抓取配置（可选）
MAX_ARTICLES_PER_SOURCE=50
REQUEST_DELAY=1.0
```

### 修改配置

可以通过修改 `utils/config.py` 中的常量来调整：

- `AI_KEYWORDS_LIST`: AI 关键词列表
- `REDDIT_SUBREDDITS_LIST`: Reddit 子版块列表

---

## 注意事项

1. **API 限制**：
   - Reddit API 有速率限制，建议设置合理的 `REQUEST_DELAY`
   - Hacker News API 无需认证，但建议控制请求频率

2. **网络连接**：
   - 确保能够访问目标网站
   - RSS feed 可能需要代理

3. **数据格式**：
   - 不同来源的文章字段可能不同
   - 建议在使用前检查字段是否存在

4. **性能考虑**：
   - 抓取大量文章可能需要较长时间
   - 建议使用合理的 `max_articles` 值

---

## 更新日志

### v1.0.0
- 初始版本
- 支持 Hacker News、Reddit、机器之心抓取
- AI 内容筛选和分类
- 多种排序方式

---

## 许可证

MIT License
