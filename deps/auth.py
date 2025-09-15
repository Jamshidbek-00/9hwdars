from fastapi import HTTPException
from  fastapi import Depends
from fastapi.security import OAuth2PasswordBearer
from jose import JWTError,jwt
from jose.constants import Algorithms
from starlette import status

from schemas import CurrentUser
from security.jwt_service import SECRET_KEY

security = OAuth2PasswordBearer(tokenUrl="/token")


def get_current_user(token:str = Depends(security)):
     try:
         payload = jwt.decode(token,SECRET_KEY,Algorithms.HS256)
         print(payload)

     except JWTError:
         raise HTTPException(status_code = status.HTTP_401_UNAUTHORIZED, detail = "Jwt is not valid")
     return CurrentUser(username=payload.get("username"), user_id = payload.get("user_id"))