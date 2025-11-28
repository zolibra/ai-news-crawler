#!/usr/bin/env python3
"""
AI 编程文章抓取器
从 Hacker News、Reddit 和机器之心抓取 AI 编程相关文章，并按评论数和热门度排序
"""

import sys
import time
from typing import List, Dict
from scrapers.hacker_news_scraper import HackerNewsScraper
from scrapers.reddit_scraper import RedditScraper
from scrapers.machine_heart_scraper import MachineHeartScraper
from filters.ai_content_filter import AIContentFilter
from utils.sorter import ArticleSorter, ArticleOutput
from utils.config import Config

class AINewsCrawler:
    """AI 新闻抓取器主类"""

    def __init__(self):
        self.hn_scraper = HackerNewsScraper()
        self.reddit_scraper = RedditScraper()
        self.machine_heart_scraper = MachineHeartScraper()
        self.ai_filter = AIContentFilter()
        self.sorter = ArticleSorter()
        self.output = ArticleOutput()

    def crawl_all_sources(self, max_articles_per_source: int = None) -> List[Dict]:
        """从所有来源抓取文章"""
        all_articles = []

        if max_articles_per_source is None:
            max_articles_per_source = Config.MAX_ARTICLES_PER_SOURCE

        print("开始抓取文章...")

        # 只抓取机器之心
        print("正在抓取机器之心...")
        try:
            mh_articles = self.machine_heart_scraper.scrape_articles(max_articles_per_source)
            all_articles.extend(mh_articles)
            print(f"机器之心: 抓取了 {len(mh_articles)} 篇文章")
        except Exception as e:
            print(f"机器之心抓取失败: {e}")

        return all_articles

    def filter_and_process_articles(self, articles: List[Dict]) -> List[Dict]:
        """筛选和处理文章"""
        print("正在筛选 AI 相关文章...")

        # 筛选 AI 相关文章
        filtered_articles = self.ai_filter.filter_articles(articles, min_score=1.0)
        print(f"筛选出 {len(filtered_articles)} 篇 AI 相关文章")

        # 为文章添加分类
        for article in filtered_articles:
            category = self.ai_filter.categorize_article(article)
            article['category'] = category

        return filtered_articles

    def sort_and_display_articles(self, articles: List[Dict], limit: int = 20, sort_by: str = 'combined'):
        """排序和显示文章"""
        if not articles:
            print("没有找到相关文章。")
            return

        print(f"正在按 {sort_by} 排序文章...")

        # 获取前 N 篇文章
        top_articles = self.sorter.get_top_articles(articles, limit, sort_by)

        # 格式化输出
        output = self.output.format_article_list(top_articles)
        print("\n" + output)

        return top_articles

    def run(self, max_articles: int = 100, display_limit: int = 20, sort_by: str = 'combined'):
        """运行抓取器"""
        print("=" * 60)
        print("AI 编程文章抓取器")
        print("=" * 60)
        print(f"配置: 每个来源最多 {max_articles} 篇文章，显示前 {display_limit} 篇")
        print(f"排序方式: {sort_by}")
        print("=" * 60)
        print()

        start_time = time.time()

        try:
            # 1. 抓取文章
            articles = self.crawl_all_sources(max_articles)

            if not articles:
                print("未能抓取到任何文章。")
                return

            print(f"总共抓取了 {len(articles)} 篇文章")

            # 2. 筛选 AI 相关文章
            ai_articles = self.filter_and_process_articles(articles)

            if not ai_articles:
                print("没有找到 AI 相关的文章。")
                return

            # 3. 排序和显示
            self.sort_and_display_articles(ai_articles, display_limit, sort_by)

            # 显示统计信息
            elapsed_time = time.time() - start_time
            print(f"\n抓取完成！用时: {elapsed_time:.2f} 秒")
            print(f"总文章数: {len(articles)}")
            print(f"AI 相关文章数: {len(ai_articles)}")

        except KeyboardInterrupt:
            print("\n\n用户中断操作")
        except Exception as e:
            print(f"\n程序运行出错: {e}")
            import traceback
            traceback.print_exc()

def main():
    """主函数"""
    import argparse

    parser = argparse.ArgumentParser(description='AI 编程文章抓取器')
    parser.add_argument('--max-articles', type=int, default=100,
                        help='每个来源最多抓取的文章数量 (默认: 100)')
    parser.add_argument('--display-limit', type=int, default=20,
                        help='显示的文章数量 (默认: 20)')
    parser.add_argument('--sort-by', choices=['popularity', 'comments', 'score', 'ai_relevance', 'time', 'combined'],
                        default='combined', help='排序方式 (默认: combined)')
    parser.add_argument('--config-check', action='store_true',
                        help='检查配置文件')

    args = parser.parse_args()

    # 检查配置
    if args.config_check:
        print("检查配置...")
        print(f"Reddit Client ID: {'已设置' if Config.REDDIT_CLIENT_ID else '未设置'}")
        print(f"Reddit Client Secret: {'已设置' if Config.REDDIT_CLIENT_SECRET else '未设置'}")
        print(f"Reddit User Agent: {Config.REDDIT_USER_AGENT}")
        print(f"Max Articles Per Source: {Config.MAX_ARTICLES_PER_SOURCE}")
        print(f"Request Delay: {Config.REQUEST_DELAY} 秒")
        print(f"AI Keywords: {len(Config.get_ai_keywords())} 个")
        print(f"Subreddits: {Config.get_subreddits()}")
        return

    # 运行抓取器
    crawler = AINewsCrawler()
    crawler.run(
        max_articles=args.max_articles,
        display_limit=args.display_limit,
        sort_by=args.sort_by
    )

if __name__ == "__main__":
    main()