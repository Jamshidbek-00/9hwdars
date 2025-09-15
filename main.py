from fastapi import HTTPException

import uvicorn
from fastapi import FastAPI,Depends
from sqlalchemy.orm import Session

from db import User,Base,endine
from deps.auth import get_current_user
from deps.db_dependency import get_db_session
from schemas import CurrentUser, LoginData, SingUpData, UserResponse
from security.jwt_service import create_access_token

app = FastAPI()

Base.metadata.create_all(endine)

@app.post("/login")
def handle_login(data:LoginData,session:Session = Depends(get_db_session)):
     user = session.query(User).filter_by(username = data.username).first()
     if not user:
         raise HTTPException(
             status_code = 401,
             detail = "User not found"
         )
     if user.password == data.password:
         return create_access_token(dict(username = user.username,user_id = user.id))
     else:
         raise HTTPException(
             status_code=401,
             detail="Parol is incorrect"
         )

@app.post("/signup",response_model=UserResponse)
def handle_singup(data:SingUpData,session:Session = Depends(get_db_session)):
    user  = User(username = data.username,password = data.password)
    session.add(user)
    session.commit()

    session.refresh(user)
    return user


@app.get("/hello")
def handle_hello(user:CurrentUser=Depends(get_current_user)):
    return f"Hello,{user.username}"

uvicorn.run(app)