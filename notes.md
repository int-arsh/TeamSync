Folder purpose samjho:

api/ - Endpoints organize karne ke liye
core/ - Configuration aur security
models/ - Database tables ki definition
schemas/ - API request/response validation
db/ - Database connection

Why v1 folder? Future mein v2 API banana ho toh easy hoga

--- 

# Database configuration
Problem

- Hardcoded values = fragile app.

Solution

- Central config layer

File: app/core/config.py

Kya kaam karegi ye file

    .env se values read

    Validate kare

    App ko ek single source de


```python
from pydantic_settings import BaseSettings

class Settings(BaseSettings):
    PROJECT_NAME: str = "TeamSync"

    DATABASE_URL: str
    SECRET_KEY: str
    ACCESS_TOKEN_EXPIRE_MINUTES: int = 60

    class Config:
        env_file = ".env"

settings = Settings()
```

---

# Database session -- connection factory

## File: app/db/session.py

### Role
- Engine create
- sesssion banaye
- FastAPI dependency provide kare

```py
from sqlalchemy import create_engine
from sqlalchemy.orm import sessionmaker
from app.core.config import settings

engine = create_engine(settings.DATABASE_URL, future=True)

SessionLocal = sessionmaker(
    autocommit=False,
    autoflush=False,
    bind=engine
)

def get_db():
    db = SessionLocal()
    try:
        yield db
    finally:
        db.close()
```

---

# Alembic Setup for Migrations
- to track the history like a version control 
**Initialize Alembic:**
```bash
alembic init alembic
```
## what it solves
- table add/remove history
- Team sync
- rollback

## update
*alembic.ini*
- sqlalchemy.url = postgresql+psycopg2://teamsync_user:teamsync_pass@localhost:5432/teamsync

*alembic/env.py*
```python
from app.db.base import Base
from app.core.config import settings

target_metadata = Base.metadata


*app/db/base.py*
```python
from sqlalchemy.orm import declarative_base

Base = declarative_base()
```
---

# FastAPI app -- entry point
*app/main.py*
- app create
- middleware
- routers mount

```python
from fastapi import FastAPI
from fastapi.middleware.cors import CORSMiddleware

app = FastAPI(title="TeamSync")

app.add_middleware(
    CORSMiddleware,
    allow_origins=["*"],
    allow_methods=["*"],
    allow_headers=["*"],
)

@app.get("/")
def root():
    return {"message": "TeamSync backend running"}

@app.get("/health")
def health():
    return {"status": "ok"}

```
---

# Run
```bash
uv run uvicorn app.main:app --reload

```


