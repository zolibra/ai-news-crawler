import requests
import time
from typing import List, Dict, Optional
from utils.config import Config

class HackerNewsScraper:
    """Hacker News 文章抓取器"""

    def __init__(self):
        self.base_url = "https://hacker-news.firebaseio.com/v0"
        self.request_delay = Config.REQUEST_DELAY

    def get_top_stories(self, limit: int = 30) -> List[int]:
        """获取热门故事ID列表"""
        try:
            response = requests.get(f"{self.base_url}/topstories.json")
            response.raise_for_status()
            return response.json()[:limit]
        except requests.RequestException as e:
            print(f"获取热门故事失败: {e}")
            return []

    def get_new_stories(self, limit: int = 30) -> List[int]:
        """获取最新故事ID列表"""
        try:
            response = requests.get(f"{self.base_url}/newstories.json")
            response.raise_for_status()
            return response.json()[:limit]
        except requests.RequestException as e:
            print(f"获取最新故事失败: {e}")
            return []

    def get_story_details(self, story_id: int) -> Optional[Dict]:
        """获取故事详情"""
        try:
            response = requests.get(f"{self.base_url}/item/{story_id}.json")
            response.raise_for_status()
            return response.json()
        except requests.RequestException as e:
            print(f"获取故事 {story_id} 详情失败: {e}")
            return None

    def get_article_text(self, url: str) -> str:
        """获取文章正文内容（简单实现）"""
        try:
            headers = {
                'User-Agent': 'Mozilla/5.0 (Macintosh; Intel Mac OS X 10_15_7) AppleWebKit/537.36'
            }
            response = requests.get(url, headers=headers, timeout=10)
            response.raise_for_status()
            return response.text
        except requests.RequestException:
            return ""

    def scrape_articles(self, max_articles: int = None) -> List[Dict]:
        """抓取文章"""
        if max_articles is None:
            max_articles = Config.MAX_ARTICLES_PER_SOURCE

        articles = []

        # 获取热门和最新故事
        top_stories = self.get_top_stories(max_articles // 2)
        new_stories = self.get_new_stories(max_articles // 2)

        all_story_ids = list(set(top_stories + new_stories))[:max_articles]

        for story_id in all_story_ids:
            story_details = self.get_story_details(story_id)

            if not story_details or not story_details.get('title'):
                continue

            article = {
                'id': story_id,
                'title': story_details.get('title', ''),
                'url': story_details.get('url', ''),
                'score': story_details.get('score', 0),
                'comment_count': story_details.get('descendants', 0),
                'author': story_details.get('by', ''),
                'time': story_details.get('time', 0),
                'source': 'Hacker News',
                'hn_link': f"https://news.ycombinator.com/item?id={story_id}"
            }

            # 如果有URL，尝试获取文章内容
            if article['url']:
                time.sleep(self.request_delay)  # 避免请求过快
                article['text'] = self.get_article_text(article['url'])
            else:
                article['text'] = ''

            articles.append(article)

        return articles