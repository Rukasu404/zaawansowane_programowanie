from sqlalchemy import create_engine
from sqlalchemy.orm import DeclarativeBase, sessionmaker

SQLALCHEMY_DATABASE_URL = "sqlite:///./movies.db"

# check_same_thread=False - SQLite domyślnie pozwala na użycie połączenia
# tylko w wątku, który je utworzył, a FastAPI obsługuje żądania w wielu wątkach
engine = create_engine(
    SQLALCHEMY_DATABASE_URL,
    connect_args={"check_same_thread": False},
)

SessionLocal = sessionmaker(bind=engine, autoflush=False)


class Base(DeclarativeBase):
    pass


def get_db():
    """Dependency FastAPI: daje sesję na czas żądania i zawsze ją zamyka."""
    db = SessionLocal()
    try:
        yield db
    finally:
        db.close()