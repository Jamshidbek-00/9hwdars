import datetime
from datetime import timedelta
from jose import jwt
from jose.constants import Algorithms

SECRET_KEY = "secret"

def create_access_token(data:dict):
    body = data.copy()


    now = datetime.datetime.utcnow()
    expire_time= now + timedelta(minutes=10)

    body.update({"exp":expire_time,"iat":now})

    return jwt.encode(body,SECRET_KEY,algorithm = "HS256")

def create_refresh_token(data:dict):
    body = data.copy()


    now = datetime.datetime.utcnow()
    expire_time= now + timedelta(days=10)

    body.update({"exp":expire_time,"iat":now})

    return jwt.encode(body,SECRET_KEY,algorithm = Algorithms.HS256)

print(create_access_token(dict(username = "ali12",roles =["ADMIN"])))