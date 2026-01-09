from repositories.user_repo import UserRepo
from entities.user import User

class MemoryUserRepo(UserRepo):
    def __init__(self):
        self.users: list[User] = [
            User(1, "Adam", 20),
            User(2, "Eva", 21)
        ]
    
    def find_all(self) -> list[User]:
        return self.users
    
    def find_by_id(self, id: int) -> User | None:
        return next((u for u in self.users if u.id == id), None)
    
    def create(self, user: User) -> User:
        self.users.append(user)
        return user
    
    def find_paginated(self, page: int, size: int) -> { list[User], int }:
        start = (page - 1) * size
        end = start + size

        items = self.users[start:end]
        total = len(self.users)

        return items, total