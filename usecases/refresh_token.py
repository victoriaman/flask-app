from infrastructure.security.jwt_service import JwtService
from repositories.refresh_token_repo import RefreshTokenRepo
from werkzeug.exceptions import Unauthorized

class CreateRefreshToken:
    def __init__(self, repo: RefreshTokenRepo):
        self.repo = repo

    def execute(self, user_id: int, old_jti: str = None):
        if old_jti:
            exist = self.repo.exist(old_jti)
            if not exist:
                raise Unauthorized('Not found provided refresh token in Db')
        
        token, jti, token_type, iat, exp = JwtService.create_refresh_token(user_id)

        # Delete all old refresh token
        self.repo.delete_by_user(user_id)
        
        self.repo.create(user_id=user_id, jti=jti, type=token_type, iat=iat, exp=exp)
        return token