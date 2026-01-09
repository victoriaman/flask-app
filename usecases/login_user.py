from repositories.user_repo import UserRepo
from werkzeug.exceptions import Unauthorized

class LoginUser:

    def __init__(self, user_repo: UserRepo):
        self.user_repo = user_repo

    def execute(self, username: str, password: str):
        user = self.user_repo.find_by_username_and_password(username, password)

        if user is None:
            raise Unauthorized("Invalid credentials")
        
        return user