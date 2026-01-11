import os
from dotenv import load_dotenv

load_dotenv()

MONGO_URI = os.getenv("MONGO_URI")
JWT_SECRET = os.getenv("JWT_SECRET")
ALGORITHM = "HS256"

if not MONGO_URI:
    raise ValueError("MONGO_URI environment variable is not set")
if not JWT_SECRET:
    raise ValueError("JWT_SECRET environment variable is not set")