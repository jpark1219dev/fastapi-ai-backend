from fastapi import APIRouter, Request, HTTPException
from fastapi.responses import RedirectResponse

#msal service
from app.services.microsoft_auth_service import (
    create_msal_app,
    SCOPES,
    REDIRECT_URI,
)

router = APIRouter()

# Development only: temporary in-memory storage.
auth_flows = {}

@router.get("/outlook")
async def outlook_login():
    
    app = create_msal_app()

    flow = app.initiate_auth_code_flow(
        scopes=SCOPES,
        redirect_uri=REDIRECT_URI,
    )

    if "error" in flow:
        raise HTTPException(400, flow.get("error"))
    
    auth_flows[flow["state"]] = flow

    return RedirectResponse(
        flow["auth_uri"]
    )

@router.get("/outlook/callback")
async def outlook_callback(request: Request):

    app = create_msal_app()

    state = request.query_params.get("state")
    flow = auth_flows.pop(state, None)

    if not flow:
        raise HTTPEXception(
            400,
            "Invalid or expired authentication flow"
        )
    try:
        result = app.acquire_token_by_auth_code_flow(
            flow,
            dict(request.query_params),
        )
    except ValueError:
        raise HTTPException(
            400,
            "Authentication failed"
        )
    
    if "access_token" not in result:
        raise HTTPException(
            401,
            result.get("error_description", "Token error")
        )
    
    return {
        "Message": "Successfully authenticated!",
        "account": result.get("id_token_claims", {}).get(
            "preferred_username"
        ),
        "token_type": result.get("token_type"),
    }