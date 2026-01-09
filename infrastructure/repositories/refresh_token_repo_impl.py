from datetime import datetime, timedelta, timezone
from sqlalchemy import select
from sqlalchemy.orm import Session
from infrastructure.models.refresh_token_model import RefreshTokenModel
from entities.refresh_token import RefreshToken
from repositories.refresh_token_repo import RefreshTokenRepo

class SqlAlchemyRefreshTokenRepo(RefreshTokenRepo):

    def __init__(self, session: Session):
        self.session = session

    def exist(self, jti: str) -> bool:
        model = self.session.get(RefreshTokenModel, jti)
        return model is not None
    
    def create(self, user_id: int, jti: str, type: str, iat: int, exp: int) -> RefreshToken:
        model = RefreshTokenModel(
            jti = jti,
            sub = str(user_id),
            type = type,
            iat = iat,
            exp = exp
        )

        self.session.add(model)
        self.session.flush()
        return RefreshToken(model.jti, model.sub, model.type, model.iat, model.exp)
    
    def delete(self, jti: str):
        model = self.session.get(RefreshTokenModel, jti)
        if model:
            return self.session.delete(model)
        return None
    
    def delete_by_user(self, user_id: str) -> int:
        number_row_deleted = self.session.query(RefreshTokenModel).filter(RefreshTokenModel.sub == str(user_id)).delete(synchronize_session='auto')

        self.session.flush()
        return number_row_deleted
            

