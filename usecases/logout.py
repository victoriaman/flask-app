from repositories.refresh_token_repo import RefreshTokenRepo

class Logout:
    def __init__(self, repo: RefreshTokenRepo):
        self.repo = repo

    def execute(self, user_id: str) -> None:
        self.repo.delete_by_user(user_id)