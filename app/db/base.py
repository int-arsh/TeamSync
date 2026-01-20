from sqlalchemy.orm import declarative_base

Base = declarative_base()

# Import all models here for Alembic's autogenerate
from app.models.user import User
# from app.models.project import Project
# from app.models.task import Task
# from app.models.workspace import Workspace

