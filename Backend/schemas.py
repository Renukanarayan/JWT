from pydantic import BaseModel


class RegisterRequest(BaseModel):

    full_name: str
    username: str
    email: str
    phone: str
    password: str


class LoginRequest(BaseModel):

    email: str
    password: str