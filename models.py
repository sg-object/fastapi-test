from sqlalchemy import Column, Integer, String, DateTime, ForeignKey
from sqlalchemy.orm import relationship

from database import Base

class User(Base):
    __tablename__ = "users"
    id = Column(String, primary_key=True)
    name = Column(String, nullable=False)

class Role(Base):
    __tablename__ = "roles"

    id = Column(Integer, primary_key=True)
    name = Column(String, nullable=False)
    crate_date = Column(DateTime, nullable=False)

class RoleConnection(Base):
    __tablename__ = "role_connections"

    id = Column(Integer, primary_key=True)
    method = Column(String, nullable=False)
    url = Column(String, nullable=False)
    role_id = Column(Integer, ForeignKey("roles.id"))
    role = relationship("Role")

class UserRole(Base):
    __tablename__ = "user_roles"
    user_id = Column(String, ForeignKey("users.id") , primary_key=True)
    role_id = Column(Integer, ForeignKey("roles.id") , primary_key=True)
    user = relationship("User")
    role = relationship("Role")
    crate_date = Column(DateTime, nullable=False)
