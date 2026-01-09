from sqlalchemy import select
from sqlalchemy.orm import Session
from repositories.user_repo import UserRepo
from infrastructure.models.user_model import UserModel
from entities.user import User
from exceptions.errors import NotFoundError

class SqlAlchemyUserRepo(UserRepo):

    def __init__(self, session: Session):
        self.session = session

    def find_all(self) -> list[User]:
        query = self.session.query(UserModel)
        items = (
            query.all()
        )
        return [User(u.id, u.name, u.age, u.version) for u in items]

    def find_paginated(self, page: int, size: int) -> { list[User], int }:
        query = self.session.query(UserModel)
        total = query.count()

        items = (
            query
                .offset((page - 1) * size)
                .limit(size)
                .all()
        )
        users = [User(u.id, u.name, u.age, u.version) for u in items]
        return users, total
    
    def find_by_id(self, id: int) -> User | None:
        item = self.session.scalar(
            select(UserModel).where(UserModel.id == id)
        )

        if item:
            return User(item.id, item.name, item.age, item.version)
        return None
    
    def find_by_username_and_password(self, username: str, password: str) -> User | None:
        item = self.session.scalar(
            select(UserModel).where(UserModel.name == username, UserModel.password == password)
        )

        if item:
            return User(item.id, item.name, item.age, item.version)
        return None
    
    def find_by_name(self, name: str) -> list[User]:
        items = (
            self.session
            .query(UserModel)
            .filter(UserModel.name.ilike(f"%{name}%"))
            .all()
        )
        
        users = [User(u.id, u.name, u.age, u.version) for u in items]

        return users

    def create(self, user: User) -> User:
        model = UserModel(name=user.name, age=user.age, password=user.password)
        self.session.add(model)
        # Only flush to get new id, commit will be performed in session_middleware.shutdown_session
        self.session.flush()
        
        return User(model.id, model.name, model.age, model.version)
    
    def update(self, user: User) -> User:
        model = self.session.get(UserModel, user.id)

        if model is None:
            raise NotFoundError(f"User with {user.id} not found")
        
        model.name = user.name
        model.age = user.age
        # version auto handled by SQLAlchemy

        self.session.flush()
        return User(model.id, model.name, model.age, model.version)