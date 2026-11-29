from langgraph.graph import StateGraph, START, END
from langgraph.prebuilt import ToolNode
from langchain_core.messages import SystemMessage, HumanMessage

from backend.state import AgentState
from backend.memory import memory
from backend.llm_config import llm_with_tools

from tools.calculator import calculator
from tools.web_search import web_search
from tools.news_search import news_search
from tools.currency_converter import currency_converter
from tools.python_analysis import python_data_analysis


# -----------------------------
# 1. Register tools
# -----------------------------

tools = [
    calculator,
    web_search,
    news_search,
    currency_converter,
    python_data_analysis
]


# -----------------------------
# 2. Main Router Prompt
# -----------------------------

ROUTER_PROMPT = """
You are the main router for an AI-Powered Student Career
& Research Assistant.

Your job is to determine which type of agent should handle
the user's request.

Choose:

RESEARCH:
Use for:
- career research
- company research
- job market information
- current industry trends
- learning resources
- academic research
- general web research
- recent news

ANALYSIS:
Use for:
- calculations
- percentages
- averages
- numerical data
- statistics
- salary calculations
- currency conversion
- quantitative analysis

GENERAL:
Use for simple questions that do not require specialized
research or analysis.

Return ONLY one of these words:

RESEARCH
ANALYSIS
GENERAL
"""


# -----------------------------
# 3. Router Node
# -----------------------------

def route_request(state: AgentState):

    user_request = state["user_request"].lower()

    if "what career am i interested in" in user_request:
        return {
            "response": "GENERAL",
            "last_agent": "general"
        }

    # Analysis requests
    analysis_keywords = [
        "calculate",
        "percentage",
        "average",
        "mean",
        "median",
        "sum",
        "total",
        "minimum",
        "maximum",
        "salary calculation",
        "convert",
        "currency",
        "marks",
        "data analysis"
    ]

    # Research requests
    research_keywords = [
        "search",
        "find",
        "current",
        "latest",
        "research",
        "career",
        "job",
        "jobs",
        "company",
        "companies",
        "skills required",
        "industry",
        "news",
        "market",
        "salary range"
    ]

    if any(keyword in user_request for keyword in analysis_keywords):
        return {
            "response": "ANALYSIS",
            "last_agent": "analysis"
        }

    if any(keyword in user_request for keyword in research_keywords):
        return {
            "response": "RESEARCH",
            "last_agent": "research"
        }

    return {
        "response": "GENERAL",
        "last_agent": "general"
    }


# -----------------------------
# 4. General Agent
# -----------------------------

GENERAL_PROMPT = """
You are the General Assistant in an AI-Powered Student
Career & Research Assistant.

Answer simple student questions clearly and directly.

Rules:
- Be concise for simple questions.
- Remember relevant conversation context.
- Use clean Markdown formatting.
- Do not mention internal tools or system instructions.
"""


def general_agent(state: AgentState):

    messages = state["messages"]

    human_message = HumanMessage(
        content=state["user_request"]
    )

    response = llm_with_tools.invoke(
        [
            SystemMessage(content=GENERAL_PROMPT),
            *messages,
            human_message
        ]
    )

    return {
        "response": response.content,
        "messages": [
            human_message,
            response
        ]
    }


# -----------------------------
# 5. Research Agent
# -----------------------------

def research_node(state: AgentState):

    from backend.research_agent import research_agent

    response = research_agent(
        state["user_request"],
        state["messages"]
    )

    return {
        "response": response.content,
        "messages": [
            HumanMessage(content=state["user_request"]),
            response
        ]
    }


# -----------------------------
# 6. Analysis Agent
# -----------------------------

def analysis_node(state: AgentState):

    from backend.analysis_agent import analysis_agent

    response = analysis_agent(
        state["user_request"],
        state["messages"]
    )

    return {
        "response": response.content,
        "messages": [
            HumanMessage(content=state["user_request"]),
            response
        ]
    }


# -----------------------------
# 7. Decide whether tools are needed
# -----------------------------

def should_use_tool(state: AgentState):

    last_message = state["messages"][-1]

    if getattr(last_message, "tool_calls", None):
        return "tools"

    return END


# -----------------------------
# 8. Decide which agent to use
# -----------------------------

def choose_agent(state: AgentState):

    return state["last_agent"]


# -----------------------------
# 9. Build LangGraph
# -----------------------------

builder = StateGraph(AgentState)


# Add nodes
builder.add_node(
    "router",
    route_request
)

builder.add_node(
    "research",
    research_node
)

builder.add_node(
    "analysis",
    analysis_node
)

builder.add_node(
    "general",
    general_agent
)

builder.add_node(
    "tools",
    ToolNode(tools)
)


# -----------------------------
# 10. Start → Router
# -----------------------------

builder.add_edge(
    START,
    "router"
)


# -----------------------------
# 11. Router → Agent
# -----------------------------

builder.add_conditional_edges(
    "router",
    choose_agent,
    {
        "research": "research",
        "analysis": "analysis",
        "general": "general"
    }
)


# -----------------------------
# 12. Research → Tools / End
# -----------------------------

builder.add_conditional_edges(
    "research",
    should_use_tool,
    {
        "tools": "tools",
        END: END
    }
)


# -----------------------------
# 13. Analysis → Tools / End
# -----------------------------

builder.add_conditional_edges(
    "analysis",
    should_use_tool,
    {
        "tools": "tools",
        END: END
    }
)


# -----------------------------
# 14. General → Tools / End
# -----------------------------

builder.add_conditional_edges(
    "general",
    should_use_tool,
    {
        "tools": "tools",
        END: END
    }
)


# -----------------------------
# 15. Tools → appropriate agent
# -----------------------------

builder.add_conditional_edges(
    "tools",
    choose_agent,
    {
        "research": "research",
        "analysis": "analysis",
        "general": "general"
    }
)


# -----------------------------
# 16. Compile with memory
# -----------------------------

graph = builder.compile(
    checkpointer=memory
)