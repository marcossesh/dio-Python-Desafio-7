from fastapi import FastAPI
from app.database import connect_to_mongo, close_mongo_connection
from app.controllers import router

app = FastAPI(title="Store API", version="0.1.0")


@app.on_event("startup")
async def startup():
    await connect_to_mongo()


@app.on_event("shutdown")
async def shutdown():
    await close_mongo_connection()


app.include_router(router)


@app.get("/health", tags=["health"])
async def health():
    """Health check endpoint"""
    return {"status": "ok"}
