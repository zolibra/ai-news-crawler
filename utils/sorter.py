from typing import List, Dict
from datetime import datetime

class ArticleSorter:
    """文章排序器"""

    @staticmethod
    def sort_by_popularity(articles: List[Dict], reverse: bool = True) -> List[Dict]:
        """按热门度排序（评论数 + 分数）"""
        def calculate_popularity(article: Dict) -> float:
            comment_count = article.get('comment_count', 0)
            score = article.get('score', 0)
            ai_score = article.get('ai_score', 0)

            # 综合评分：评论数权重 60%，分数权重 40%，AI 相关性权重 20%
            popularity = (comment_count * 0.6) + (score * 0.4) + (ai_score * 0.2)
            return popularity

        return sorted(articles, key=calculate_popularity, reverse=reverse)

    @staticmethod
    def sort_by_comments(articles: List[Dict], reverse: bool = True) -> List[Dict]:
        """按评论数排序"""
        return sorted(articles, key=lambda x: x.get('comment_count', 0), reverse=reverse)

    @staticmethod
    def sort_by_score(articles: List[Dict], reverse: bool = True) -> List[Dict]:
        """按分数排序"""
        return sorted(articles, key=lambda x: x.get('score', 0), reverse=reverse)

    @staticmethod
    def sort_by_ai_relevance(articles: List[Dict], reverse: bool = True) -> List[Dict]:
        """按 AI 相关性排序"""
        return sorted(articles, key=lambda x: x.get('ai_score', 0), reverse=reverse)

    @staticmethod
    def sort_by_time(articles: List[Dict], reverse: bool = True) -> List[Dict]:
        """按时间排序"""
        return sorted(articles, key=lambda x: x.get('time', 0), reverse=reverse)

    @staticmethod
    def sort_by_combined_score(articles: List[Dict], reverse: bool = True) -> List[Dict]:
        """按综合分数排序"""
        def calculate_combined_score(article: Dict) -> float:
            comment_count = article.get('comment_count', 0)
            score = article.get('score', 0)
            ai_score = article.get('ai_score', 0)
            time_factor = ArticleSorter._calculate_time_factor(article.get('time', 0))

            # 综合评分公式
            combined = (comment_count * 0.5) + (score * 0.3) + (ai_score * 0.4) * time_factor
            return combined

        return sorted(articles, key=calculate_combined_score, reverse=reverse)

    @staticmethod
    def _calculate_time_factor(timestamp: float) -> float:
        """计算时间因子（越新的文章权重越高）"""
        if not timestamp:
            return 1.0

        current_time = datetime.now().timestamp()
        age_hours = (current_time - timestamp) / 3600

        # 时间衰减函数：1 周内文章权重为 1.0，之后逐渐降低
        if age_hours <= 168:  # 1 周
            return 1.0
        elif age_hours <= 720:  # 1 个月
            return 0.8
        elif age_hours <= 2160:  # 3 个月
            return 0.6
        else:
            return 0.4

    @staticmethod
    def get_top_articles(articles: List[Dict], limit: int = 20, sort_by: str = 'combined') -> List[Dict]:
        """获取前 N 篇文章"""
        if sort_by == 'popularity':
            sorted_articles = ArticleSorter.sort_by_popularity(articles)
        elif sort_by == 'comments':
            sorted_articles = ArticleSorter.sort_by_comments(articles)
        elif sort_by == 'score':
            sorted_articles = ArticleSorter.sort_by_score(articles)
        elif sort_by == 'ai_relevance':
            sorted_articles = ArticleSorter.sort_by_ai_relevance(articles)
        elif sort_by == 'time':
            sorted_articles = ArticleSorter.sort_by_time(articles)
        else:  # combined
            sorted_articles = ArticleSorter.sort_by_combined_score(articles)

        return sorted_articles[:limit]


class ArticleOutput:
    """文章输出格式化"""

    @staticmethod
    def format_article_list(articles: List[Dict], show_rank: bool = True) -> str:
        """格式化文章列表输出"""
        if not articles:
            return "没有找到相关文章。"

        output = []
        output.append("=" * 60)
        output.append("AI 编程热门文章排行")
        output.append("=" * 60)
        output.append("")

        for i, article in enumerate(articles, 1):
            rank = f"{i}." if show_rank else "•"

            # 基本信息
            title = article.get('title', '无标题')
            source = article.get('source', '未知来源')
            comment_count = article.get('comment_count', 0)
            score = article.get('score', 0)
            ai_score = article.get('ai_score', 0)

            output.append(f"{rank} [{source}] {title}")

            # 统计信息
            stats = f"   评论数: {comment_count} | 热门度: {score}"
            if ai_score > 0:
                stats += f" | AI相关性: {ai_score:.1f}"
            output.append(stats)

            # 链接
            link = article.get('hn_link') or article.get('permalink') or article.get('url', '')
            if link:
                output.append(f"   链接: {link}")

            # 分类信息（如果有）
            category = article.get('category')
            if category:
                output.append(f"   分类: {category}")

            output.append("")

        return "\n".join(output)

    @staticmethod
    def format_article_details(article: Dict) -> str:
        """格式化单篇文章详情"""
        output = []
        output.append("=" * 60)
        output.append(f"文章详情: {article.get('title', '无标题')}")
        output.append("=" * 60)
        output.append(f"来源: {article.get('source', '未知来源')}")
        output.append(f"作者: {article.get('author', '未知作者')}")
        output.append(f"评论数: {article.get('comment_count', 0)}")
        output.append(f"分数: {article.get('score', 0)}")
        output.append(f"AI相关性: {article.get('ai_score', 0):.1f}")

        if article.get('category'):
            output.append(f"分类: {article.get('category')}")

        output.append(f"链接: {article.get('hn_link') or article.get('permalink') or article.get('url', '')}")

        # 显示部分文本内容
        text = article.get('text', '') or article.get('selftext', '')
        if text:
            preview = text[:500] + "..." if len(text) > 500 else text
            output.append("")
            output.append("内容预览:")
            output.append("-" * 40)
            output.append(preview)

        return "\n".join(output)