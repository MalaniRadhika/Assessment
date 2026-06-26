# from datetime import timedelta ,datetime
# from jose import jwt 

# from passlib.context import CryptContext 
# from config import * 
# pwd_context = CryptContext(
#     schemes=["bcrypt"],
#     deprecated="auto"
# )

# def hash_password(password):
#     return pwd_context.hash(password)


# def verify_password(
#         plain,hashed
# ):
#     return pwd_context.verify(plain,hashed)

# def create_acces_token(data):
#     payload = data.copy()
#     expire = datetime.utcnow() + timedelta(minutes = ACCESS_TOKEN_EXPIRE_MINUTES)

#     payload["exp"] = expire 
#     return jwt.encode(payload,JWT_SECRET, algorithm=JWT_ALGORITHM)

















from datetime import timedelta, datetime
from jose import jwt
from passlib.context import CryptContext
from config import ACCESS_TOKEN_EXPIRE_MINUTES, JWT_SECRET, JWT_ALGORITHM

# ✅ BEST FIX: Argon2 (no bcrypt issues)
pwd_context = CryptContext(
    schemes=["argon2"],
    deprecated="auto"
)


def hash_password(password: str) -> str:
    return pwd_context.hash(password)


def verify_password(plain: str, hashed: str) -> bool:
    return pwd_context.verify(plain, hashed)


def create_access_token(data: dict):
    payload = data.copy()

    expire = datetime.utcnow() + timedelta(
        minutes=ACCESS_TOKEN_EXPIRE_MINUTES
    )

    payload["exp"] = expire

    return jwt.encode(
        payload,
        JWT_SECRET,
        algorithm=JWT_ALGORITHM
    )