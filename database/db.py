from pymongo import AsyncMongoClient
from beanie import init_beanie
from schema.user import User

async def dbConnection(MONGO_URI: str):
    client=AsyncMongoClient(MONGO_URI)
    await init_beanie(database=client.db_name, document_models=[User])
    print('DATABASE CONNECTED')