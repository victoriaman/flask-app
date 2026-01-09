from entities.user import User
from repositories.user_repo import UserRepo
from schemas.user_response import UserResponse
from exceptions.errors import ConflictError, NotFoundError

class UpdateUser:

    def __init__(self, repo: UserRepo):
        self.repo = repo

    def execute(self, id: int, name: str, age: int, existing_version: int) -> UserResponse:
        user = self.repo.find_by_id(id)

        if user is None:
            raise NotFoundError(f"Not found user with id {id}")

        if user.version != existing_version:
            raise ConflictError("User is modified by another request")

        user.name = name
        user.age = age
        
        updated_user = self.repo.update(user)
        return UserResponse.from_entity(updated_user)