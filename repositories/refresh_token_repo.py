from abc import ABC, abstractmethod
from entities.refresh_token import RefreshToken

class RefreshTokenRepo(ABC):

    @abstractmethod
    def exist(self, jti: str) -> bool:
        pass

    @abstractmethod
    def create(self, user_id: int, jti: str, type: str, iat: int, exp: int) -> RefreshToken:
        pass

    @abstractmethod
    def delete(self, jti: str) -> None:
        pass

    @abstractmethod
    def delete_by_user(self, user_id: str) -> None:
        pass