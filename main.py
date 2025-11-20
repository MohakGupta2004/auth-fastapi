from fastapi import FastAPI
from database.db import dbConnection
from routes.auth.auth import router as auth_router
from config import MONGO_URI

app=FastAPI()

print(MONGO_URI)

@app.on_event("startup")
async def connection():
    await dbConnection(MONGO_URI)



@app.get('/')
def health() -> object:
    return {
        "status": "ok"
    }

app.include_router(auth_router)
