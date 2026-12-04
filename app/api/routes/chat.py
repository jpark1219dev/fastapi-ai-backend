from fastapi import APIRouter, HTTPException
from pydantic import BaseModel
from openai import OpenAIError

#openai service
from app.services.openai_service import generate_response

router = APIRouter()

class ChatRequest(BaseModel):
    message: str

# Response model
class ChatResponse(BaseModel):
    response: str

# Chat endpoint
# HTTP POST /chat
# Accepts a ChatRequest model and returns a ChatResponse model
# Uses the generate_response function from the openai_service module to generate a response
# If the response is not generated successfully, it raises an HTTPException with a 502 status code
@router.post("", response_model=ChatResponse)
async def chat(request: ChatRequest):

    try:
        ai_response = await generate_response(request.message)

        return ChatResponse(
            response=ai_response
        )

    except OpenAIError:
        raise HTTPException(
            status_code=502,
            detail="Unable to get a response from OpenAI."
        )