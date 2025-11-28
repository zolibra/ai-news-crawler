import os
from dotenv import load_dotenv
from typing import List

# 加载环境变量
load_dotenv()

class Config:
    """配置类"""

    # Reddit API 配置
    REDDIT_CLIENT_ID = os.getenv('REDDIT_CLIENT_ID')
    REDDIT_CLIENT_SECRET = os.getenv('REDDIT_CLIENT_SECRET')
    REDDIT_USER_AGENT = os.getenv('REDDIT_USER_AGENT', 'ai_news_crawler/1.0')

    # 抓取配置
    MAX_ARTICLES_PER_SOURCE = int(os.getenv('MAX_ARTICLES_PER_SOURCE', 50))
    REQUEST_DELAY = float(os.getenv('REQUEST_DELAY', 1))

    # AI 关键词
    AI_KEYWORDS_LIST = [
        "AI", "artificial intelligence", "machine learning", "deep learning", "neural network",
        "ChatGPT", "Claude", "Copilot", "Gemini", "LLM", "large language model",
        "TensorFlow", "PyTorch", "scikit-learn", "OpenAI", "Anthropic",
        "coding", "programming", "development", "software", "code generation",
        "GPT", "transformer", "BERT", "natural language processing", "NLP",
        "computer vision", "CV", "reinforcement learning", "RL", "automation"
    ]

    # Reddit 子版块
    REDDIT_SUBREDDITS_LIST = [
        "programming", "MachineLearning", "artificial",
        "learnpython", "learnprogramming", "Python", "devops"
    ]

    @classmethod
    def get_ai_keywords(cls) -> List[str]:
        """获取 AI 关键词列表"""
        return cls.AI_KEYWORDS_LIST

    @classmethod
    def get_subreddits(cls) -> List[str]:
        """获取 Reddit 子版块列表"""
        return cls.REDDIT_SUBREDDITS_LIST