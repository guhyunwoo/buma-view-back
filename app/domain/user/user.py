from sqlalchemy import Column, Integer, String, Enum
from sqlalchemy.orm import DeclarativeBase

from app.domain.user.role import Role


class User(DeclarativeBase):
    __tablename__ = "user"
    id = Column(Integer, primary_key=True)
    name = Column(String)
    studentGrade = Column(Integer)
    studentClass = Column(Integer)
    studentNumber = Column(Integer)
    email = Column(String)
    role = Column(Enum(Role))
