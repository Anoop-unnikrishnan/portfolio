import os
from dotenv import load_dotenv
from fastapi import FastAPI, HTTPException
from google import genai
from pydantic import BaseModel

load_dotenv()

app = FastAPI()

class ChatRequest(BaseModel):
    message: str

@app.get("/health")
def health_check():
    return {
        "status": "running",
        "message": "Portfolio AI backend is working"
    }

@app.post("/api/chat")
def chat(request: ChatRequest):

    api_key = os.getenv("GEMINI_API_KEY")

    if not api_key:
        raise HTTPException(
            status_code=500,
            detail="Gemini API key is not configured"
        )

    try:
        client = genai.Client(api_key=api_key)
        
        prompt = "You are a helpful portfolio assistant. Answer briefly.\n\nUser question: " + request.message

        response = client.models.generate_content(
            model="gemini-3.8-flash",
            contents=prompt
        )

        return {
            "question": request.message,
            "answer": response.text
        }

    except Exception as e:
        print("Gemini API error:", repr(e))
        raise HTTPException(
            status_code=502,
            detail=str(e)
    )