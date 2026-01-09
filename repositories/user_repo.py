from abc import ABC, abstractmethod
from entities.user import User

class UserRepo(ABC):

    @abstractmethod
    def find_all(self) -> list[User]:
        pass
    
    @abstractmethod
    def find_by_id(self, id: int) -> User | None:
        pass

    @abstractmethod
    def find_by_username_and_password(self, username: str, password: str) -> User | None:
        pass

    @abstractmethod
    def find_paginated(self, page: int, size: int) -> { list[User], int }:
        pass

    @abstractmethod
    def find_by_name(self, name: str) -> list[User]:
        pass

    @abstractmethod
    def create(self, user: User) -> User:
        pass

    @abstractmethod
    def update(self, user: User) -> User:
        pass
