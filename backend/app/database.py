from sqlmodel import SQLModel, Session, create_engine
from app.config import DATABASE_URL

# check_same_thread=False is only needed for SQLite; harmless to leave in.
engine = create_engine(DATABASE_URL, echo=False, connect_args={"check_same_thread": False})


def create_db_and_tables():
    """Creates all tables based on SQLModel classes. Call once on startup."""
    SQLModel.metadata.create_all(engine)


def get_session():
    """Dependency that provides a database session to routes, then closes it."""
    with Session(engine) as session:
        yield session
