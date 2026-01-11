import bcrypt
from jose import jwt
from datetime import datetime, timedelta
from app.core.config import JWT_SECRET, ALGORITHM

def hash_password(password: str) -> str:
    # Encode password to bytes
    password_bytes = password.encode('utf-8')
    # Generate salt and hash password
    salt = bcrypt.gensalt()
    hashed = bcrypt.hashpw(password_bytes, salt)
    # Return as string
    return hashed.decode('utf-8')

def verify_password(plain: str, hashed: str) -> bool:
    # Encode both to bytes
    plain_bytes = plain.encode('utf-8')
    hashed_bytes = hashed.encode('utf-8')
    # Verify password
    return bcrypt.checkpw(plain_bytes, hashed_bytes)

def create_access_token(data: dict):
    to_encode = data.copy()
    expire = datetime.utcnow() + timedelta(hours=1)
    to_encode.update({"exp": int(expire.timestamp())})
    return jwt.encode(to_encode, JWT_SECRET, algorithm=ALGORITHM)
