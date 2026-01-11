from dotenv import load_dotenv

# This is the line that actually searches for and loads your .env file
load_dotenv()
from pymongo import MongoClient
from app.core.config import MONGO_URI

client = MongoClient(MONGO_URI)
db = client["fastapi_auth"]
users_collection = db["users"]
