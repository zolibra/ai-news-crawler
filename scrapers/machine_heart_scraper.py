import requests
import time
import feedparser
from datetime import datetime
from typing import List, Dict, Optional
from utils.config import Config

class MachineHeartScraper:
    """机器之心文章抓取器"""

    def __init__(self):
        self.rss_url = "https://www.jiqizhixin.com/rss"
        self.request_delay = Config.REQUEST_DELAY
        self.headers = {
            'User-Agent': 'Mozilla/5.0 (Macintosh; Intel Mac OS X 10_15_7) AppleWebKit/537.36 (KHTML, like Gecko) Chrome/120.0.0.0 Safari/537.36'
        }

    def parse_rss_feed(self, max_articles: int) -> List[Dict]:
        """解析RSS feed获取文章列表"""
        articles = []
        
        try:
            # 使用requests获取RSS内容
            response = requests.get(self.rss_url, headers=self.headers, timeout=10)
            response.raise_for_status()
            
            # 使用feedparser解析RSS
            feed = feedparser.parse(response.content)
            
            if feed.bozo and feed.bozo_exception:
                print(f"RSS解析警告: {feed.bozo_exception}")
            
            # 处理每个条目
            for idx, entry in enumerate(feed.entries[:max_articles]):
                try:
                    title = entry.get('title', '').strip()
                    url = entry.get('link', '').strip()
                    
                    if not title or not url:
                        continue
                    
                    # 获取发布时间
                    article_time = int(datetime.now().timestamp())
                    if entry.get('published'):
                        try:
                            # feedparser会自动解析发布时间
                            published_time = entry.get('published_parsed')
                            if published_time:
                                article_time = int(time.mktime(published_time))
                        except:
                            pass
                    
                    # 获取作者
                    author = '机器之心'
                    if entry.get('author'):
                        author = entry.get('author', '机器之心')
                    elif entry.get('authors'):
                        author = entry.get('authors')[0].get('name', '机器之心') if entry.get('authors') else '机器之心'
                    
                    article = {
                        'id': f"mh_{idx}_{hash(url) % 1000000}",
                        'title': title,
                        'url': url,
                        'score': 0,  # RSS feed通常没有评分
                        'comment_count': 0,  # RSS feed通常没有评论数
                        'author': author,
                        'time': article_time,
                        'source': '机器之心',
                        'text': ''  # 根据计划，不需要抓取正文内容
                    }
                    articles.append(article)
                    
                except Exception as e:
                    print(f"解析RSS条目失败: {e}")
                    continue
                    
        except requests.RequestException as e:
            print(f"获取RSS feed失败: {e}")
        except Exception as e:
            print(f"解析RSS feed失败: {e}")
        
        return articles

    def scrape_articles(self, max_articles: int = None) -> List[Dict]:
        """抓取文章"""
        if max_articles is None:
            max_articles = Config.MAX_ARTICLES_PER_SOURCE
        
        articles = []
        
        # 等待请求延迟
        time.sleep(self.request_delay)
        
        # 从RSS feed解析文章列表
        articles = self.parse_rss_feed(max_articles)
        
        return articles

