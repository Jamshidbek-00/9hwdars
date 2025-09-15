from pydantic import BaseModel


class UserResponse(BaseModel):
    id: int
    username: str
    password: str


class SingUpData(BaseModel):
    username: str
    password: str


class LoginData(BaseModel):
    username: str
    password: str


class CurrentUser(BaseModel):
    username: str
    user_id: int