from langchain_tavily import TavilySearch
from dotenv import load_dotenv

load_dotenv()


news_search = TavilySearch(
    max_results=5,
    topic="news"
)