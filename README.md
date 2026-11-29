# AI-Powered Student Career & Research Assistant

This project is an AI-powered multi-agent assistant designed to help students with career research, academic research, data analysis, calculations, currency conversion, and general questions.

The system uses LangGraph to coordinate different agents and tools, FastAPI as the backend, and Streamlit as the user interface.

## Project Objective

The objective of this project is to develop an AI-powered multi-agent assistant that can understand student requests, identify the appropriate task, select suitable tools, and generate a structured response.

The system is designed to support students in areas such as:

* Career and job research
* Academic and technology research
* Current web and news research
* Numerical and data analysis
* Mathematical calculations
* Currency conversion
* General student questions

The assistant uses LangGraph to coordinate different agents and tools, while SQLite-based conversation memory allows the system to maintain context across messages.

## Features

* Multi-agent AI architecture using LangGraph
* Router Agent for task classification
* Research Agent
* Analysis Agent
* General Agent
* Web search
* Latest news search
* Mathematical calculations
* Currency conversion
* Basic numerical data analysis
* Conversation memory using SQLite
* FastAPI backend
* Streamlit chat interface
* Tool calling and agentic decision-making
* Basic API error handling
* Structured Markdown responses

## Technology Stack

* Python
* LangChain
* LangGraph
* Groq LLM
* FastAPI
* Streamlit
* Tavily Search
* SQLite
* Pandas
* Requests

## Application Screenshots

### Streamlit Application Interface

![Streamlit Application](streamlit_application.png)

### System Architecture Diagram

![System Architecture](architecture_diagram.png)

## Project Structure

```text
PROJECT STUDENT CAREER ASSISTANT
│
├── backend/
│   ├── api.py
│   ├── graph.py
│   ├── state.py
│   ├── memory.py
│   ├── llm_config.py
│   ├── research_agent.py
│   └── analysis_agent.py
│
├── tools/
│   ├── calculator.py
│   ├── currency_converter.py
│   ├── news_search.py
│   ├── python_analysis.py
│   └── web_search.py
│
├── data/
│   └── .gitkeep
│
├── main.py
├── requirements.txt
├── README.md
├── .env.example
└── .gitignore
```

## Installation

### 1. Download the Project

Download or copy the project folder to your computer.

Open PowerShell and navigate to the project directory.

Example:

```powershell
cd "C:\Users\User\Downloads\PROJECT STUDENT CAREER ASSISTANT"
```

### 2. Create a Virtual Environment

Create a Python virtual environment:

```powershell
python -m venv .venv
```

Activate the virtual environment:

```powershell
.venv\Scripts\activate
```

### 3. Install Dependencies

Install all required Python packages:

```powershell
pip install -r requirements.txt
```

## Environment Variables

The application requires API keys for the Groq LLM and Tavily Search.

A template file named `.env.example` is included in the project.

Create a new `.env` file in the project root directory and add:

```env
GROQ_API_KEY=your_groq_api_key
TAVILY_API_KEY=your_tavily_api_key
```

Replace the placeholder values with valid API keys.

Do not share API keys publicly.

The `.env` file is excluded through `.gitignore`.

## Running the Application

The application consists of two parts:

1. FastAPI backend
2. Streamlit frontend

Both need to be running at the same time.

### 1. Start FastAPI Backend

Open the first PowerShell terminal.

Activate the virtual environment if necessary:

```powershell
.venv\Scripts\activate
```

Run:

```powershell
uvicorn backend.api:app --reload
```

The FastAPI backend will run at:

```text
http://127.0.0.1:8000
```

### 2. Start Streamlit Frontend

Open a second PowerShell terminal in the same project directory.

Activate the virtual environment:

```powershell
.venv\Scripts\activate
```

Run:

```powershell
streamlit run main.py
```

The Streamlit application will open in the web browser.

### 3. FastAPI Documentation

Interactive API documentation is available at:

```text
http://127.0.0.1:8000/docs
```

The main API endpoints include:

* `GET /`
* `GET /health`
* `POST /chat`

## System Architecture

```text
User
  │
  ▼
Streamlit Chat Interface
  │
  ▼
FastAPI Backend
  │
  ▼
LangGraph Workflow
  │
  ▼
Router Agent
  │
  ├───────────────┬────────────────┐
  ▼               ▼                ▼
Research Agent  Analysis Agent  General Agent
  │               │                │
  ├── Web Search  ├── Calculator   │
  └── News Search ├── Currency     │
                  │   Converter    │
                  └── Python Data  │
                      Analysis     │
                  │                │
                  └──────┬─────────┘
                         ▼
                 SQLite Conversation
                       Memory
                         │
                         ▼
                  Final AI Response
                         │
                         ▼
                  Streamlit Interface
```

## How the System Works

The system processes a user's request through the following workflow:

1. The user enters a request through the Streamlit chat interface.
2. Streamlit sends the request to the FastAPI backend.
3. FastAPI sends the request to the LangGraph workflow.
4. The Router Agent identifies the type of request.
5. The request is routed to the appropriate agent:

   * Research Agent
   * Analysis Agent
   * General Agent
6. The selected agent uses the appropriate tools when necessary.
7. Tool results are returned to the agent.
8. SQLite conversation memory maintains the conversation context using a unique `thread_id`.
9. The final response is returned to the Streamlit interface.

This allows the assistant to make decisions about which agent and tool should be used instead of relying on a single fixed response process.

## Available Tools

| Tool                 | Purpose                                               |
| -------------------- | ----------------------------------------------------- |
| Calculator           | Performs mathematical calculations                    |
| Web Search           | Searches for current information from the web         |
| News Search          | Searches for recent news and developments             |
| Currency Converter   | Converts currencies using exchange-rate data          |
| Python Data Analysis | Performs basic statistical analysis on numerical data |

## Agents

### Router Agent

The Router Agent analyzes the user's request and determines which agent should handle it.

It can route requests to:

* Research Agent
* Analysis Agent
* General Agent

### Research Agent

The Research Agent handles research-related requests such as:

* Career research
* Company research
* Job market information
* Industry trends
* Academic research
* Recent news
* Learning resources

It can use the Web Search and News Search tools when external information is required.

### Analysis Agent

The Analysis Agent handles quantitative and analytical requests such as:

* Mathematical calculations
* Percentages
* Averages
* Statistical analysis
* Salary calculations
* Currency conversion
* Numerical data analysis

It can use the Calculator, Currency Converter, and Python Data Analysis tools.

### General Agent

The General Agent handles simple questions that do not require specialized research or numerical analysis.

## Example Queries

### Career Research

```text
Find the current skills required for Data Analyst jobs in Malaysia.
```

### Academic Research

```text
Find recent developments in Artificial Intelligence.
```

### Data Analysis

```text
Calculate the average of these student marks: 70, 80, 65, 90, 75.
```

### Currency Conversion

```text
Convert 500 MYR to USD.
```

### General Question

```text
What is Python?
```

## Conversation Memory

The application uses the LangGraph SQLite Checkpointer to store conversation state.

Each conversation is associated with a unique `thread_id`.

This allows the assistant to maintain relevant context across multiple messages within the same conversation.

The SQLite database is created locally at `data/chat_memory.db` when the application starts. The database is intentionally not included in this submission so that previous conversation history is not shared. The `data/` directory is included, and a fresh database will be created when you run the application.

## Error Handling

The application includes basic error handling for backend and API failures.

For example, when the Groq API rate limit is reached, the FastAPI backend returns an appropriate HTTP error response and the Streamlit interface displays a user-friendly message instead of exposing the full technical traceback.

## Testing

The system has been tested across the main components of the application.

### FastAPI Health Check

The `/health` endpoint returns:

```json
{
  "status": "healthy"
}
```

### Router

The Router Agent has been tested with different types of requests and successfully identifies:

* Analysis requests
* Research requests
* General requests

### Calculator Tool

Example:

```text
Calculate 15% of RM500.
```

Result:

```text
RM75.00
```

### Currency Converter

Example:

```text
Convert 500 MYR to USD.
```

The tool successfully performs the currency conversion using exchange-rate data.

### Python Data Analysis

Example:

```text
Calculate the median of these student marks:
70, 80, 65, 90, 75.
```

Result:

```text
Median = 75.00
```

### Web Search

Example:

```text
Search for the current skills required for Data Analysts in 2026.
```

The Web Search tool successfully retrieves current information when the API service is available.

### Conversation Memory

Conversation memory was tested using the same `thread_id` across multiple messages.

Example:

```text
User:
I am interested in becoming a Data Analyst.

User:
What career am I interested in?
```

The assistant was able to retrieve the relevant information from the previous conversation.

## Troubleshooting

### FastAPI Connection Error

If Streamlit cannot connect to the backend, make sure the FastAPI server is running:

```powershell
uvicorn backend.api:app --reload
```

### Missing API Key

If the application reports that an API key is missing:

1. Check that `.env` exists in the project root.
2. Check that `GROQ_API_KEY` is provided.
3. Check that `TAVILY_API_KEY` is provided.

### API Rate Limit

If the AI service returns a rate-limit error, the API provider may have temporarily reached its usage limit.

Wait for the limit to reset or use another valid API key.

### Dependency Error

If a package is missing, run:

```powershell
pip install -r requirements.txt
```

## Project Status

The core system has been implemented and tested, including:

* Multi-agent LangGraph workflow
* Router Agent
* Research Agent
* Analysis Agent
* General Agent
* FastAPI backend
* Streamlit user interface
* Five integrated tools
* Tool calling
* SQLite conversation memory
* Groq LLM integration
* Basic API error handling
* Project documentation

This project is prepared for local demonstration. Runtime behaviour depends on valid API credentials, installed dependencies, and the availability and usage limits of the external services.

## Notes for Local Demonstration

The application is designed to be run locally.

To run the complete application:

**Terminal 1:**

```powershell
uvicorn backend.api:app --reload
```

**Terminal 2:**

```powershell
streamlit run main.py
```

Both terminals must remain running while using the application.

## Author

**Nurhafni Amani Binti Zaki**

Interested in Artificial Intelligence, Machine Learning, 
Agentic AI and intelligent application development.

GitHub: https://github.com/nrhafniizaki-blip
