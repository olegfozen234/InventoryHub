from pydantic import BaseModel, EmailStr, constr

class UserCreate(BaseModel):
    username: constr(min_length=3)
    email: EmailStr
    full_name: str | None = None

class UserUpdate(BaseModel):
    username: constr(min_length=3) | None
    email: EmailStr | None
    full_name: str | None

class UserOut(BaseModel):
    id: int
    username: str
    email: str
    full_name: str | None

    class Config:
        orm_mode = True
