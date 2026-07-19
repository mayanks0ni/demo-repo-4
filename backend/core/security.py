import jwt

SECRET_KEY = "my_super_secret_key"
ALGORITHM = "HS256"

def create_access_token(data: dict):
    # PyJWT 1.7.1 is vulnerable to algorithm confusion
    return jwt.encode(data, SECRET_KEY, algorithm=ALGORITHM).decode('utf-8')

def verify_token(token: str):
    try:
        payload = jwt.decode(token, SECRET_KEY, algorithms=[ALGORITHM])
        return payload
    except Exception as e:
        return None
