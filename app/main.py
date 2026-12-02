# app dependency imports
from fastapi import FastAPI, HTTPException
from pydantic import BaseModel
from openai import OpenAIError

# app configuration
from app.api.routes import health
from app.core.config import settings

#openai service
from app.openai_service import generate_response

# mangum (AWS Lambda)
from mangum import Mangum

# Create the main FastAPI application instance
app = FastAPI(
    title=settings.app_name,
    debug=settings.debug,
    version="1.0.0",
)

# Register the health router with the main FastAPI application
# All routes inside this router will start with /api/v1
# The "Health" tag groups these endpoints in Swagger documentation
app.include_router(health.router, prefix="/api/v1", tags=["Health"])

# Request model
class ChatRequest(BaseModel):
    message: str

# Response model
class ChatResponse(BaseModel):
    response: str

# Root endpoint
# HTTP GET /
# Returns a welcome message when someone accesses the base URL
@app.get("/")
async def root():
    return {
        "message": "Welcome to FastAPI AI Backend"
    }

# Browser version endpoint
# HTTP GET /json/version
# Returns information about the application in a JSON response
# This endpoint can be useful for tools that check browser/debugging information
@app.get("/json/version")
async def json_version():
    return {
        "Browser": "FastAPI",
        "Protocol-Version": "1.3"
    }

# Chat endpoint
# HTTP POST /chat
# Accepts a ChatRequest model and returns a ChatResponse model
# Uses the generate_response function from the openai_service module to generate a response
# If the response is not generated successfully, it raises an HTTPException with a 502 status code
@app.post("/chat", response_model=ChatResponse)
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

# AWS Lambda entry point
handler = Mangum(app)