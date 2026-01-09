from sqlalchemy import String, BigInteger
from sqlalchemy.orm import Mapped, mapped_column
from infrastructure.db import Base

class RefreshTokenModel(Base):
    __tablename__ = "refresh_token"

    jti: Mapped[str] = mapped_column(String, primary_key=True)
    sub: Mapped[str] = mapped_column(String, nullable=False)
    type: Mapped[str] = mapped_column(String, default="refresh", nullable=False)
    iat: Mapped[int] = mapped_column(BigInteger, nullable=False)
    exp: Mapped[int] = mapped_column(BigInteger, nullable=False)
