
from sqlalchemy import Column, String, Integer, ForeignKey
from database import Base

class User(Base):
    __tablename__ = "users"
    id = Column(String, primary_key=True)
    email = Column(String, unique=True)
    password = Column(String)
    role = Column(String)

class Session(Base):
    __tablename__ = "sessions"
    id = Column(String, primary_key=True)
    mentor_id = Column(String)
    student_id = Column(String)
    status = Column(String)

class Message(Base):
    __tablename__ = "messages"
    id = Column(Integer, primary_key=True, index=True)
    session_id = Column(String)
    sender_id = Column(String)
    message = Column(String)
