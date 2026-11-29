from langchain_groq import ChatGroq
from dotenv import load_dotenv

from tools.calculator import calculator
from tools.web_search import web_search
from tools.news_search import news_search
from tools.currency_converter import currency_converter
from tools.python_analysis import python_data_analysis


load_dotenv()


# -----------------------------
# Create the LLM
# -----------------------------

llm = ChatGroq(
    model="openai/gpt-oss-20b",
    temperature=0,
    max_tokens=600
)


# -----------------------------
# Register tools
# -----------------------------

tools = [
    calculator,
    web_search,
    news_search,
    currency_converter,
    python_data_analysis
]


# LLM with tool-calling capability
llm_with_tools = llm.bind_tools(tools)