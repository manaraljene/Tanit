from fastapi import FastAPI
from api.router import router

app = FastAPI(title="Generative AI Agent")
app.include_router(router)
