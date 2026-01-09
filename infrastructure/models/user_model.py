from sqlalchemy import Integer, String
from sqlalchemy.orm import Mapped, mapped_column
from infrastructure.db import Base

class UserModel(Base):
    __tablename__ = "users1"

    id: Mapped[int] = mapped_column(Integer, primary_key=True)
    name: Mapped[str] = mapped_column(String, nullable=False)
    password: Mapped[str] = mapped_column(String, nullable=False)
    age: Mapped[int] = mapped_column(Integer, nullable=False)
    version: Mapped[int] = mapped_column(Integer, nullable=False, default=1)

    __mapper_args__ = {
        "version_id_col": version
    }