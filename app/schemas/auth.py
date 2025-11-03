from pydantic import BaseModel, EmailStr

class UserVerify(BaseModel):
    email: EmailStr
    code: str

class ResponseMessage(BaseModel):
    message: str
    status: int

class Token(BaseModel):
    access_token: str
    refresh_token: str
    token_type: str = "bearer"

class RefreshToken(BaseModel):
    refresh_token: str