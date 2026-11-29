from fastapi import FastAPI, HTTPException
from pydantic import BaseModel

from backend.graph import graph


app = FastAPI(
    title="AI-Powered Student Career & Research Assistant",
    description="Backend API for the Student Career & Research Assistant",
    version="1.0.0"
)


class ChatRequest(BaseModel):
    message: str
    thread_id: str = "default-user"


@app.get("/")
def home():
    return {
        "message": "Student Career & Research Assistant API is running!"
    }


@app.get("/health")
def health_check():
    return {
        "status": "healthy"
    }


@app.post("/chat")
def chat(request: ChatRequest):

    try:
        config = {
            "configurable": {
                "thread_id": request.thread_id
            }
        }

        result = graph.invoke(
            {
                "user_request": request.message,
                "response": "",
            },
            config=config
        )

        return {
            "thread_id": request.thread_id,
            "message": request.message,
            "response": result["response"]
        }


    except Exception as e:

        error_message = str(e)

        if "429" in error_message or "Too Many Requests" in error_message:
            raise HTTPException(
                status_code=429,
                detail="AI service is temporarily unavailable because the API rate limit has been reached. Please try again later."
            )

        raise HTTPException(
            status_code=500,
            detail="An unexpected error occurred while processing your request."
        )