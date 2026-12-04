# app dependency imports
from fastapi import FastAPI, HTTPException

# app settings
from app.core.config import settings

# app api routes configuration
from app.api.routes import health
from app.api.routes import chat
from app.api.routes import auth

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
app.include_router(health.router, prefix="/api/v1/health", tags=["Health"])
app.include_router(chat.router, prefix="/api/v1/chat", tags=["Chat"])
app.include_router(auth.router, prefix="/api/v1/auth", tags=["Auth"])

# Root endpoints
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

# AWS Lambda entry point
handler = Mangum(app)