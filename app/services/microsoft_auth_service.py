import os
import msal

CLIENT_ID = os.getenv("MICROSOFT_CLIENT_ID")
CLIENT_SECRET = os.getenv("MICROSOFT_CLIENT_SECRET")
TENANT_ID = os.getenv("MICROSOFT_TENANT_ID")

AUTHORITY = (
    f"https://login.microsoftonline.com/{TENANT_ID}"
)

SCOPES = [
    "User.Read",
    "Mail.Read",
]

REDIRECT_URI = os.getenv("MICROSOFT_REDIRECT_URI")

def create_msal_app():
    return msal.ConfidentialClientApplication(
        client_id=CLIENT_ID,
        client_credential=CLIENT_SECRET,
        authority=AUTHORITY,
    )