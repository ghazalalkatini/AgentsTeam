from __future__ import annotations

import asyncio
import json
import os
from pathlib import Path
from uuid import uuid4

from fastapi import FastAPI, HTTPException, Query
from fastapi.middleware.cors import CORSMiddleware
from fastapi.responses import StreamingResponse
from pydantic import BaseModel
from sqlalchemy import text
from dotenv import load_dotenv

load_dotenv(Path(__file__).resolve().parent.parent / ".env")

from .agent_registry import AGENTS
from .agents.engine import AgentEngine
from .database import SessionLocal, engine
from .models import Approval, Base, Deliverable, Event, Message, Project, Task

Base.metadata.create_all(engine)

app = FastAPI(title="AgentsTeam Command Center", version="1.0")
app.add_middleware(CORSMiddleware, allow_origins=["http://localhost:3000", "http://127.0.0.1:3000"], allow_credentials=True, allow_methods=["*"], allow_headers=["*"])

engine_runner = AgentEngine(AGENTS)


class ProjectCreate(BaseModel):
    title: str
    description: str = ""
    mode: str = "supervised"
    selected_agents: list[str] = []


class ApprovalUpdate(BaseModel):
    status: str
    feedback: str = ""


def to_dict(obj):
    return {column.name: getattr(obj, column.name) for column in obj.__table__.columns}


@app.get("/api/health")
def health():
    return {"status": "ok", "mock_mode": os.getenv("MOCK_MODE", "false").lower() == "true"}


@app.get("/api/agents")
def agents():
    return AGENTS


@app.get("/api/projects")
def projects():
    db = SessionLocal()
    items = db.query(Project).order_by(Project.created_at.desc()).all()
    result = [to_dict(item) for item in items]
    db.close()
    return result


@app.post("/api/projects")
async def create_project(payload: ProjectCreate):
    project_id = f"project-{uuid4().hex[:12]}"
    plan = [
        {"step": 1, "phase": "A", "agent": "phasea", "action": "Analyze brief and requirements"},
        {"step": 2, "phase": "B", "agent": "phaseb", "action": "Develop space planning concepts"},
        {"step": 3, "phase": "C", "agent": "phasec", "action": "Create prompt and moodboard specifications"},
        {"step": 4, "phase": "D", "agent": "phased", "action": "Produce design analysis and final prompts"},
    ]
    db = SessionLocal()
    project = Project(id=project_id, title=payload.title, description=payload.description, mode=payload.mode, plan=json.dumps(plan), status="pending")
    db.add(project)
    db.commit()
    db.close()
    asyncio.create_task(engine_runner.execute(project_id, payload.title, payload.description, payload.mode, payload.selected_agents))
    return {"id": project_id, "plan": plan}


@app.get("/api/tasks")
def tasks(project_id: str | None = None):
    db = SessionLocal()
    query = db.query(Task)
    if project_id:
        query = query.filter(Task.project_id == project_id)
    items = [to_dict(item) for item in query.order_by(Task.created_at.desc()).all()]
    db.close()
    return items


@app.get("/api/approvals")
def approvals(status: str | None = None):
    db = SessionLocal()
    query = db.query(Approval)
    if status:
        query = query.filter(Approval.status == status)
    items = [to_dict(item) for item in query.order_by(Approval.created_at.desc()).all()]
    db.close()
    return items


@app.post("/api/approvals/{approval_id}")
def resolve_approval(approval_id: str, payload: ApprovalUpdate):
    if payload.status not in ("approved", "rejected", "revision"):
        raise HTTPException(400, "Invalid approval status")
    db = SessionLocal()
    item = db.get(Approval, approval_id)
    if not item:
        db.close()
        raise HTTPException(404, "Approval not found")
    item.status = payload.status
    item.feedback = payload.feedback
    db.commit()
    db.close()
    return {"id": approval_id, "status": payload.status}


@app.get("/api/deliverables")
def deliverables(project_id: str | None = None):
    db = SessionLocal()
    query = db.query(Deliverable)
    if project_id:
        query = query.filter(Deliverable.project_id == project_id)
    items = [to_dict(item) for item in query.order_by(Deliverable.created_at.desc()).all()]
    db.close()
    return items


@app.get("/api/events")
def events(workflow_id: str | None = None, limit: int = Query(default=200, le=1000)):
    db = SessionLocal()
    query = db.query(Event)
    if workflow_id:
        query = query.filter(Event.workflow_id == workflow_id)
    rows = query.order_by(Event.id.desc()).limit(limit).all()
    db.close()
    return [to_dict(row) for row in reversed(rows)]


@app.get("/api/messages")
def messages(project_id: str | None = None):
    db = SessionLocal()
    query = db.query(Message)
    if project_id:
        query = query.filter(Message.project_id == project_id)
    rows = [to_dict(row) for row in query.order_by(Message.created_at.desc()).limit(500).all()]
    db.close()
    return rows


@app.post("/api/messages")
def send_message(sender: str, recipient: str, content: str, project_id: str = ""):
    db = SessionLocal()
    item = Message(id=f"msg-{uuid4().hex[:12]}", project_id=project_id, sender=sender, recipient=recipient, type="user_message", content=content)
    db.add(item)
    db.commit()
    db.close()
    return {"id": item.id}


@app.get("/api/events/stream")
async def event_stream(after: int = 0):
    async def generator():
        last_id = after
        while True:
            db = SessionLocal()
            rows = db.query(Event).filter(Event.id > last_id).order_by(Event.id.asc()).all()
            db.close()
            for row in rows:
                last_id = row.id
                payload = json.loads(row.payload)
                yield f"id: {row.id}\ndata: {json.dumps({'type': row.type, 'payload': payload, 'workflow_id': row.workflow_id, 'created_at': row.created_at.isoformat()})}\n\n"
            await asyncio.sleep(1)
    return StreamingResponse(generator(), media_type="text/event-stream", headers={"Cache-Control": "no-cache"})
