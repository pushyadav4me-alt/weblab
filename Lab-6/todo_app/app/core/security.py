from passlib.context import CryptContext
from jose import jwt

SECRET_KEY = "secret"
ALGORITHM = "HS256"

# Use PBKDF2 to avoid passlib+bcrypt backend issues with newer bcrypt versions.
pwd = CryptContext(schemes=["pbkdf2_sha256"], deprecated="auto")

def hash_password(p):
    return pwd.hash(p)

def verify_password(p, h):
    return pwd.verify(p, h)

def create_token(data):
    return jwt.encode(data, SECRET_KEY, algorithm=ALGORITHM)