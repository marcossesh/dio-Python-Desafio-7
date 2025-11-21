from motor.motor_asyncio import AsyncIOMotorClient, AsyncIOMotorDatabase
from app.config import settings


class MongoClient:
    client: AsyncIOMotorClient = None
    db: AsyncIOMotorDatabase = None


mongo = MongoClient()


async def connect_to_mongo():
    mongo.client = AsyncIOMotorClient(settings.database_url)
    mongo.db = mongo.client[settings.database_name]
    print("Connected to MongoDB")


async def close_mongo_connection():
    mongo.client.close()
    print("Closed MongoDB connection")
