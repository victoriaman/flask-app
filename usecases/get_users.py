from repositories.user_repo import UserRepo
from exceptions.errors import BadRequestError

class GetUsers:

    def __init__(self, repo: UserRepo):
        self.repo = repo

    def execute(self, page: int, size: int):
        if page < 1 or size < 1:
            raise BadRequestError("Invalid pagination params")
        items, total = self.repo.find_paginated(page, size)

        return {
            "items": items,
            "page": page,
            "size": size,
            "total": total
        }
    
    def find_by_name(self, name: str):
        if name is None:
            raise BadRequestError("Missing name")
        items = self.repo.find_by_name(name)

        return items