from datetime import datetime

from sqlalchemy import Boolean, Column, DateTime, ForeignKey, Integer, String, Text

from .database import Base


class Project(Base):
    __tablename__ = "projects"
    id = Column(String, primary_key=True)
    title = Column(String, nullable=False)
    description = Column(Text, default="")
    status = Column(String, default="pending")
    mode = Column(String, default="supervised")
    plan = Column(Text, default="[]")
    created_at = Column(DateTime, default=datetime.utcnow)
    updated_at = Column(DateTime, default=datetime.utcnow, onupdate=datetime.utcnow)


class Task(Base):
    __tablename__ = "tasks"
    id = Column(String, primary_key=True)
    project_id = Column(String, ForeignKey("projects.id"))
    agent_id = Column(String)
    title = Column(String)
    status = Column(String, default="pending")
    input = Column(Text, default="")
    output = Column(Text, default="")
    error = Column(Text, default="")
    created_at = Column(DateTime, default=datetime.utcnow)
    updated_at = Column(DateTime, default=datetime.utcnow, onupdate=datetime.utcnow)


class Event(Base):
    __tablename__ = "events"
    id = Column(Integer, primary_key=True, autoincrement=True)
    workflow_id = Column(String)
    type = Column(String)
    payload = Column(Text)
    created_at = Column(DateTime, default=datetime.utcnow)


class Approval(Base):
    __tablename__ = "approvals"
    id = Column(String, primary_key=True)
    project_id = Column(String)
    workflow_id = Column(String)
    status = Column(String, default="pending")
    title = Column(String)
    deliverable = Column(Text, default="")
    feedback = Column(Text, default="")
    created_at = Column(DateTime, default=datetime.utcnow)


class Deliverable(Base):
    __tablename__ = "deliverables"
    id = Column(String, primary_key=True)
    project_id = Column(String)
    task_id = Column(String)
    title = Column(String)
    content = Column(Text)
    file_path = Column(String)
    created_at = Column(DateTime, default=datetime.utcnow)


class Message(Base):
    __tablename__ = "messages"
    id = Column(String, primary_key=True)
    project_id = Column(String)
    sender = Column(String)
    recipient = Column(String)
    type = Column(String)
    content = Column(Text)
    created_at = Column(DateTime, default=datetime.utcnow)

