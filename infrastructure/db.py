from sqlalchemy import create_engine
from sqlalchemy.orm import sessionmaker, DeclarativeBase, scoped_session

DATABASE_URL = "postgresql://admin:admin@localhost:5432/ntg_jvm_agent"

engine = create_engine(DATABASE_URL, echo=True)
SessionFactory = sessionmaker(bind=engine)
Session = scoped_session(SessionFactory)

class Base(DeclarativeBase):
    pass