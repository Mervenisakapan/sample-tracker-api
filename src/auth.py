import bcrypt
import os
import jwt
from datetime import datetime, timedelta, timezone
from dotenv import load_dotenv



def hash_password(password:str) -> str:

    bytes = password.encode('utf-8')

    salt = bcrypt.gensalt()

    hash = bcrypt.hashpw(bytes, salt)

    return hash.decode("utf-8")

def verify_password(plain_password: str, hashed_password: str) -> bool:

    userBytes = plain_password.encode('utf-8')

    return bcrypt.checkpw(userBytes, hashed_password.encode('utf-8'))

load_dotenv() 
SECRET_KEY = os.getenv("JWT_SECRET_KEY", "dev-secret")

ALGORITHM = "HS256"

def create_access_token(username: str) -> str: 
    expire = datetime.now(timezone.utc) + timedelta(minutes=60)

    payload = {"sub": username, "exp": expire}

    return jwt.encode(payload, SECRET_KEY, algorithm=ALGORITHM)

def decode_access_token(token: str) -> str | None:
    try:
        payload = jwt.decode(token, SECRET_KEY, algorithms=[ALGORITHM])

        return payload.get("sub")
    
    except jwt.InvalidTokenError:
        return None