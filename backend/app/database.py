from sqlalchemy import URL, create_engine
from sqlalchemy.orm import DeclarativeBase, sessionmaker

from .config import settings

url = URL.create(
    drivername="postgresql+psycopg",
    username=settings.postgres_user,
    password=settings.postgres_password,
    host = settings.postgres_host,
    port = settings.postgres_port,
    database=settings.postgres_db                              
)

engine = create_engine(url)
SessionLocal = sessionmaker(autoflush=False, bind=engine)                  


class Base(DeclarativeBase):
    pass


def get_db():
    db = SessionLocal()
    try:
        yield db
    finally:
        db.close()