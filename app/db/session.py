from sqlalchemy import create_engine
 
from sqlalchemy.orm import sessionmaker
from app.core.config import settings

engine = create_engine(
    settings.DATABASE_URL,
    pool_pre_ping = True, # Verify connection before using
    echo=settings.DEBUG,  # Log slq 
    future=True)

SessionLocal = sessionmaker(
    autocommit=False,
    autoflush=False,
    bind=engine
)


def get_db():
    '''creates a new database session for each req'''
    db = SessionLocal()
    
    # fastapi dependency injection in routes
    try:
        yield db
    finally:
        db.close()
    