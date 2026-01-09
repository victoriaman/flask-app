from entities.user import User
from repositories.user_repo import UserRepo
from exceptions.errors import NotFoundError

class GetUser:

    def __init__(self, repo: UserRepo):
        self.repo = repo

    def execute(self, id: int) -> User | Exception:
        user = self.repo.find_by_id(id)
        if user is None:
            raise NotFoundError(f"User {id} not found")
        return user