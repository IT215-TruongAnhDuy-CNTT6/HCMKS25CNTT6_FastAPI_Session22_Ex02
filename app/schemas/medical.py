from typing import Literal
from pydantic import BaseModel, Field

class MedicalRegisterRequest(BaseModel):
    username: str
    password: str = Field(min_length=8)
    role: Literal["doctor", "pharmacist"]

class MedicalLoginRequest(BaseModel):
    username: str
    password: str

class TokenResponse(BaseModel):
    access_token: str
    token_type: str