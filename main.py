# Feature branch update
from fastapi import FastAPI
from app.api import router

app = FastAPI(title="Customer Review LLM API")

app.include_router(router)
print("Feature Review UI Added")
