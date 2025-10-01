from pydantic import BaseModel

# request/response model

class RegsiterRequest(BaseModel):

    username: str
    email: str 
    password: str
    first_name: str
    last_name: str

class LoginRequest(BaseModel):

    username: str
    password: str 

class LoginResponse(BaseModel):

    username: str
    access_token: str
    token_type: str = 'bearer'
    user: dict

