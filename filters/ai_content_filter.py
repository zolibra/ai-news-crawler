import re
from typing import List, Dict, Set
from utils.config import Config

class AIContentFilter:
    """AI 内容筛选器"""

    def __init__(self):
        self.ai_keywords = Config.get_ai_keywords()
        self.ai_keywords_lower = [keyword.lower() for keyword in self.ai_keywords]

        # 编译正则表达式模式
        self.keyword_patterns = [
            re.compile(r'\b' + re.escape(keyword) + r'\b', re.IGNORECASE)
            for keyword in self.ai_keywords
        ]

        # Reddit 相关的 AI flair
        self.ai_flairs = [
            'AI', 'Machine Learning', 'Deep Learning', 'NLP', 'Computer Vision',
            'Artificial Intelligence', 'ML', 'Neural Networks', 'GPT', 'LLM'
        ]

        # 高权重关键词
        self.high_weight_keywords = {
            'AI': 3.0, 'artificial intelligence': 3.0,
            'machine learning': 3.0, 'deep learning': 3.0,
            'neural network': 3.0, 'ChatGPT': 2.5,
            'Claude': 2.5, 'Copilot': 2.5, 'Gemini': 2.5,
            'LLM': 2.5, 'large language model': 2.5,
            'TensorFlow': 2.0, 'PyTorch': 2.0, 'OpenAI': 2.0,
            'Anthropic': 2.0, 'GPT': 2.0, 'transformer': 2.0
        }

    def is_ai_related(self, article: Dict) -> bool:
        """判断文章是否与 AI 相关"""
        score = self.calculate_ai_score(article)
        return score > 0

    def calculate_ai_score(self, article: Dict) -> float:
        """计算文章的 AI 相关性得分"""
        score = 0.0

        # 检查标题
        title = article.get('title', '')
        title_score = self._calculate_text_score(title)
        score += title_score * 1.5  # 标题权重更高

        # 检查文本内容
        text = article.get('text', '') or article.get('selftext', '')
        text_score = self._calculate_text_score(text)
        score += text_score

        # 检查 flair（仅限 Reddit）
        flair = article.get('flair', '')
        if flair and any(ai_flair.lower() in flair.lower() for ai_flair in self.ai_flairs):
            score += 2.0

        # 检查子版块（仅限 Reddit）
        subreddit = article.get('subreddit', '').lower()
        ai_subreddits = ['machinelearning', 'artificial', 'learnmachinelearning']
        if any(ai_sub in subreddit for ai_sub in ai_subreddits):
            score += 1.5

        return score

    def _calculate_text_score(self, text: str) -> float:
        """计算文本的 AI 相关性得分"""
        if not text:
            return 0.0

        text_lower = text.lower()
        score = 0.0

        # 检查每个关键词
        for keyword in self.ai_keywords_lower:
            if keyword in text_lower:
                # 获取关键词权重
                weight = self.high_weight_keywords.get(keyword, 1.0)

                # 计算出现次数
                count = text_lower.count(keyword)
                score += weight * count

        return score

    def filter_articles(self, articles: List[Dict], min_score: float = 1.0) -> List[Dict]:
        """筛选 AI 相关文章"""
        filtered_articles = []

        for article in articles:
            ai_score = self.calculate_ai_score(article)

            if ai_score >= min_score:
                # 添加 AI 得分到文章中
                article['ai_score'] = ai_score
                filtered_articles.append(article)

        return filtered_articles

    def get_keyword_matches(self, text: str) -> Set[str]:
        """获取文本中匹配的关键词"""
        matches = set()
        text_lower = text.lower()

        for keyword in self.ai_keywords_lower:
            if keyword in text_lower:
                matches.add(keyword)

        return matches

    def categorize_article(self, article: Dict) -> str:
        """对文章进行分类"""
        title = article.get('title', '').lower()
        text = (article.get('text', '') or article.get('selftext', '')).lower()

        # 检查不同类型的 AI 内容
        categories = {
            'LLM/Chatbot': ['chatgpt', 'claude', 'copilot', 'gemini', 'llm', 'gpt', 'chatbot'],
            'Machine Learning': ['machine learning', 'ml', 'supervised', 'unsupervised', 'regression'],
            'Deep Learning': ['deep learning', 'neural network', 'cnn', 'rnn', 'lstm', 'transformer'],
            'Computer Vision': ['computer vision', 'cv', 'image recognition', 'object detection'],
            'NLP': ['nlp', 'natural language processing', 'text analysis', 'sentiment'],
            'AI Tools': ['ai tool', 'ai assistant', 'automation', 'code generation'],
            'AI Research': ['research', 'paper', 'study', 'breakthrough', 'advance']
        }

        for category, keywords in categories.items():
            if any(keyword in title or keyword in text for keyword in keywords):
                return category

        return 'General AI'