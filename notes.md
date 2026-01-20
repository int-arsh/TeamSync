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
---

# Till now ...

## TeamSync Backend

Backend for team collaboration platform.

### Tech Stack
- FastAPI
- PostgreSQL
- SQLAlchemy
- Alembic
- Docker

### Setup
1. Create `.env`
2. Run `docker-compose up -d`
3. Run `uvicorn app.main:app --reload`


---
# Day 3

## User Model + Security Functions

### User Database Model 
*app/models/user.py*
- create users tabke in database

```python
from sqlalchemy import Boolean, Column, Integer, String, DateTime
from sqlalchemy.sql import func
from app.db.session import Base


class User(Base):
    __tablename__ = "users"

    id = Column(Integer, primary_key=True, index=True)
    email = Column(String, unique=True, index=True, nullable=False)
    hashed_password = Column(String, nullable=False)
    full_name = Column(String, nullable=True)
    is_active = Column(Boolean, default=True)
    is_superuser = Column(Boolean, default=False)
    created_at = Column(DateTime(timezone=True), server_default=func.now())
    updated_at = Column(DateTime(timezone=True), onupdate=func.now())

    def __repr__(self):
        return f"<User {self.email}>"
```

---
## Database base setup

- import all models in one place so alembic can use
*app/db/base.py*
```python
# Import all models here for Alembic auto-detection
from app.db.session import Base
from app.models.user import User

# Future imports
# from app.models.workspace import Workspace
# from app.models.project import Project
# from app.models.task import Task
```

---

## Configuration
*app/core/config.py*
- basic changes from last time

--- 

## security functions
*app/core/security.py*
- password hashing and jwt token functions
```bash
SIGNUP:
plain password
→ bcrypt hash
→ store hash

LOGIN:
plain password
→ verify against hash
→ create JWT

AUTH REQUEST:
JWT
→ verify signature + expiry
→ extract user id
```

### 1. Password Functions:

- get_password_hash(): Plain password → Secure hash
- verify_password(): Login time verification

### 2. JWT Functions:

- create_access_token(): User login → JWT token banao
- decode_access_token(): Token → User data nikalo

Why bcrypt? Industry standard, slow by design (brute-force attacks hard)
Why JWT? Stateless authentication - server ko session store nahi karna padta

---

## Database migration

### Create migration 
```bash
alembic revision --autogenerate -m "Create users table"
```
### Apply migration
```bash
alembic upgrade head
```

### vErify - database
```bash
docker exec -it teamsync_postgres psql -U teamsync_user -d teamsync
```
```bash
# show tables
\dt

# To view the table structure (columns, types):
\d users

# to view all rows in the users tavble
SELECT * FROM users;

```

