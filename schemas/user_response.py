from pydantic import BaseModel
from entities.user import User

class UserResponse(BaseModel):
    id: int
    name: str
    age: int
    version: int

    @staticmethod
    def from_entity(user: User) -> UserResponse:
        return UserResponse(
            id=user.id,
            name=user.name,
            age=user.age,
            version=user.version,
        )