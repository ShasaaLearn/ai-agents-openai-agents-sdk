from fastapi import FastAPI
from app.core.settings import settings
from scalar_fastapi import get_scalar_api_reference
from app.modules.agents.router import agents_router 

app = FastAPI(app_name=settings.app_name, version=settings.version)

app.include_router(agents_router)

@app.get("/")
async def root():
    return {"message": f"Welcome to {settings.app_name}! Version: {settings.version}"}

@app.get("/health")
async def health_check():
    return {"status": "Ok"}

@app.get("/scalar")
async def get_scalar():
    return get_scalar_api_reference(
        title=app.title,
        openapi_url=app.openapi_url,
    )