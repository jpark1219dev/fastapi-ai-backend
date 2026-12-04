Package	List and Purposes
- fastapi:  Creates REST API endpoints
- uvicorn:  Runs your backend server
- pydantic: Validates API requests and responses
- pytest:   Runs automated tests
- httpx:    Sends HTTP requests for testing
- ruff: Python linting and formatting
- msal: Microsoft OAuth authentication

Starting app
- run project with "uv run uvicorn app.main:app"

Exporting project dependnecies to 'requirements.txt' for AWS Lambda
- uv export --no-dev --format requirements-txt -o requirements.txt

Install dependencies into the deployment folder which is 'lambda_package'
- uv pip install -r requirements.txt `
    --target lambda_package `
    --python-version 3.12 `
    --python-platform x86_64-manylinux2014

Using Powershell terminal from root level -> Copy application into deployment folder which is 'lambda_package' under 'app' directory with below command
- "Copy-Item -Recurse app lambda_package\app"

Using Powershell terminal from root level -> Create a ZIP file 'lambda-deploy.zip' with below command
- "Compress-Archive `
    -Path lambda_package\* `
    -DestinationPath lambda-deploy.zip `
    -Force"

