import praw
import time
from typing import List, Dict, Optional
from utils.config import Config

class RedditScraper:
    """Reddit 文章抓取器"""

    def __init__(self):
        self.reddit = None
        self.request_delay = Config.REQUEST_DELAY
        self._init_reddit()

    def _init_reddit(self):
        """初始化 Reddit 连接"""
        try:
            self.reddit = praw.Reddit(
                client_id=Config.REDDIT_CLIENT_ID,
                client_secret=Config.REDDIT_CLIENT_SECRET,
                user_agent=Config.REDDIT_USER_AGENT
            )
            # 测试连接
            self.reddit.user.me()
            print("Reddit 连接成功")
        except Exception as e:
            print(f"Reddit 连接失败: {e}")
            self.reddit = None

    def is_connected(self) -> bool:
        """检查是否已连接到 Reddit"""
        return self.reddit is not None

    def get_subreddit_posts(self, subreddit_name: str, limit: int = 10, sort: str = 'hot') -> List[Dict]:
        """获取子版块帖子"""
        if not self.is_connected():
            print("Reddit 未连接")
            return []

        posts = []

        try:
            subreddit = self.reddit.subreddit(subreddit_name)

            if sort == 'hot':
                submissions = subreddit.hot(limit=limit)
            elif sort == 'new':
                submissions = subreddit.new(limit=limit)
            elif sort == 'top':
                submissions = subreddit.top(limit=limit, time_filter='week')
            else:
                submissions = subreddit.hot(limit=limit)

            for submission in submissions:
                post = {
                    'id': submission.id,
                    'title': submission.title,
                    'url': submission.url,
                    'score': submission.score,
                    'comment_count': submission.num_comments,
                    'author': str(submission.author) if submission.author else '[deleted]',
                    'time': submission.created_utc,
                    'source': f'Reddit/r/{subreddit_name}',
                    'permalink': f"https://reddit.com{submission.permalink}",
                    'selftext': submission.selftext if submission.is_self else '',
                    'flair': submission.link_flair_text or '',
                    'subreddit': subreddit_name
                }

                # 如果是外部链接，尝试获取内容
                if not submission.is_self and submission.url:
                    # 这里可以添加获取外部链接内容的功能
                    # 但为了简化，先跳过
                    post['text'] = ''
                else:
                    post['text'] = post['selftext']

                posts.append(post)
                time.sleep(self.request_delay)

        except Exception as e:
            print(f"获取子版块 {subreddit_name} 帖子失败: {e}")

        return posts

    def scrape_articles(self, max_articles: int = None) -> List[Dict]:
        """从多个子版块抓取文章"""
        if max_articles is None:
            max_articles = Config.MAX_ARTICLES_PER_SOURCE

        if not self.is_connected():
            print("Reddit 未连接，无法抓取文章")
            return []

        articles = []
        subreddits = Config.get_subreddits()
        posts_per_subreddit = max(1, max_articles // len(subreddits))

        for subreddit in subreddits:
            print(f"正在抓取 r/{subreddit}...")
            posts = self.get_subreddit_posts(subreddit, posts_per_subreddit)
            articles.extend(posts)

        return articles

    def search_posts(self, query: str, limit: int = 20) -> List[Dict]:
        """搜索帖子"""
        if not self.is_connected():
            print("Reddit 未连接")
            return []

        posts = []

        try:
            # 搜索多个子版块
            subreddits = '+'.join(Config.get_subreddits())
            search_results = self.reddit.subreddit(subreddits).search(query, limit=limit, time_filter='week')

            for submission in search_results:
                post = {
                    'id': submission.id,
                    'title': submission.title,
                    'url': submission.url,
                    'score': submission.score,
                    'comment_count': submission.num_comments,
                    'author': str(submission.author) if submission.author else '[deleted]',
                    'time': submission.created_utc,
                    'source': f'Reddit/search/{query}',
                    'permalink': f"https://reddit.com{submission.permalink}",
                    'selftext': submission.selftext if submission.is_self else '',
                    'flair': submission.link_flair_text or '',
                    'subreddit': submission.subreddit.display_name
                }

                posts.append(post)
                time.sleep(self.request_delay)

        except Exception as e:
            print(f"搜索帖子失败: {e}")

        return posts