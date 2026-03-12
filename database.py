from sqlalchemy import create_engine
from sqlalchemy.orm import sessionmaker, declarative_base
from config import settings

# 1. The Engine: This is the actual "connection" to the database.
# It uses the URL we built in config.py
engine = create_engine(settings.database_url)

# 2. SessionLocal: This is a "factory" for database sessions.
# Every time someone visits your API, we will create a new session
# so they can talk to the database independently.
SessionLocal = sessionmaker(autocommit=False, autoflush=False, bind=engine)

# 3. Base: This is the "parent" class for all our database tables.
# Later, our Book table will inherit from this.
Base = declarative_base()

# 4. get_db: This is a specialized function (a "Dependency").
# It ensures that we open a connection when a request starts
# and always CLOSE it when the request finishes, so we don't leak memory.
def get_db():
    db = SessionLocal()
    try:
        yield db
    finally:
        db.close()
