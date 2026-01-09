from entities.user import User
from repositories.user_repo import UserRepo
from schemas.user_response import UserResponse

class CreateUserUsecase:

    def __init__(self, repo: UserRepo):
        self.repo = repo

    def execute(self, name: str, age: int, password: str) -> UserResponse:
        users = self.repo.find_all()
        new_id = max([u.id for u in users], default = 0) + 1
        new_user = User(new_id, name, age, version=1, password=password)
        created_user = self.repo.create(new_user)
        return UserResponse.from_entity(created_user)