from pydantic import BaseModel, Field

class CreateUserRequest(BaseModel):
    name: str = Field(min_length=1)
    age: int = Field(ge=0)
    password: str = Field(min_length=3)

class UpdateUserRequest(BaseModel):
    id: int = Field(ge=1)
    name: str = Field(min_length=1)
    age: int = Field(ge=0)