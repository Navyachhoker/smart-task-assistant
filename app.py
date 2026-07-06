from fastapi import FastAPI

from api.routes import router

app = FastAPI(
    title="Smart Task Assistant",
    version="1.0.0",
)

app.include_router(router)