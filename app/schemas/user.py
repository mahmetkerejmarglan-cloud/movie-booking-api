from pydantic import BaseModel, EmailStr
from datetime import datetime
from app.models.user import Role


class UserCreate(BaseModel):
    email: EmailStr
    password: str


from pydantic import BaseModel, ConfigDict

class UserResponse(BaseModel):
    id: int
    email: EmailStr
    role: Role
    is_active: bool
    created_at: datetime

    model_config = ConfigDict(from_attributes=True)

        
class Token(BaseModel):
    access_token: str
    token_type: str
