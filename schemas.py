from pydantic import BaseModel, ConfigDict, EmailStr, Field


class STaskBase(BaseModel):
    name: str
    description: str | None = None
    is_completed: bool = False

class STaskAdd(STaskBase):
    pass

class STask(STaskBase):
    id: int

    model_config = ConfigDict(from_attributes=True)

class STaskUpdate(STaskBase):
    name: str | None = None
    description: str | None = None
    is_completed: bool | None = None

class SUserRegister(BaseModel):
    email: EmailStr
    password: str = Field(min_length=8, max_length=128)

class SUserLogin(BaseModel):
    email: EmailStr
    password: str

class SUser(BaseModel):
    id: int
    email: str

    model_config = ConfigDict(from_attributes=True)