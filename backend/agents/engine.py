import asyncio
import json
import os
from pathlib import Path
from uuid import uuid4

import httpx

from ..database import SessionLocal
from ..models import Approval, Deliverable, Event, Task


class AgentEngine:
    def __init__(self, agent_registry):
        self.agents = agent_registry
        self.running = set()

    def _emit(self, workflow_id: str, event_type: str, payload: dict):
        db = SessionLocal()
        try:
            db.add(Event(workflow_id=workflow_id, type=event_type, payload=json.dumps(payload)))
            db.commit()
        finally:
            db.close()

    async def execute(self, project_id: str, project_title: str, description: str, mode: str, selected: list[str]):
        workflow_id = f"wf-{uuid4().hex[:12]}"
        self.running.add(workflow_id)
        self._emit(workflow_id, "workflow.started", {"project_id": project_id, "mode": mode})
        phases = [a for a in self.agents if not selected or a["id"] in selected or a["phase"] in selected]
        for index, agent in enumerate(phases):
            if workflow_id not in self.running:
                self._emit(workflow_id, "workflow.cancelled", {"workflow_id": workflow_id})
                return
            task_id = f"task-{uuid4().hex[:12]}"
            db = SessionLocal()
            task = Task(
                id=task_id,
                project_id=project_id,
                agent_id=agent["id"],
                title=f"{agent['role']} work for {project_title}",
                status="in_progress",
                input=description,
            )
            db.add(task)
            db.commit()
            db.close()
            self._emit(workflow_id, "task.assigned", {"task_id": task_id, "agent_id": agent["id"]})
            self._emit(workflow_id, "agent.started", {"agent_id": agent["id"], "task_id": task_id})
            try:
                output = await self._run_agent(agent, project_title, description)
                db = SessionLocal()
                task = db.get(Task, task_id)
                task.output = output
                task.status = "completed"
                db.commit()
                deliverable_id = f"del-{uuid4().hex[:12]}"
                safe_name = re_safe(project_title)
                relative = Path("deliverables") / safe_name / f"{agent['phase']}-{task_id}.md"
                full_path = Path(__file__).resolve().parent.parent.parent / relative
                full_path.parent.mkdir(parents=True, exist_ok=True)
                full_path.write_text(output, encoding="utf-8")
                db.add(Deliverable(id=deliverable_id, project_id=project_id, task_id=task_id, title=f"{agent['name']} deliverable", content=output, file_path=str(relative)))
                db.commit()
                db.close()
                self._emit(workflow_id, "deliverable.created", {"deliverable_id": deliverable_id, "task_id": task_id})
                self._emit(workflow_id, "agent.completed", {"agent_id": agent["id"], "task_id": task_id})
                if mode in ("supervised", "manual"):
                    approval_id = f"approval-{uuid4().hex[:12]}"
                    db = SessionLocal()
                    db.add(Approval(id=approval_id, project_id=project_id, workflow_id=workflow_id, title=f"Review {agent['name']} output", deliverable=output))
                    db.commit()
                    db.close()
                    self._emit(workflow_id, "approval.requested", {"approval_id": approval_id, "agent_id": agent["id"]})
                    await self._wait_for_approval(approval_id)
            except Exception as exc:
                db = SessionLocal()
                task = db.get(Task, task_id)
                task.status = "failed"
                task.error = str(exc)
                db.commit()
                db.close()
                self._emit(workflow_id, "agent.failed", {"agent_id": agent["id"], "task_id": task_id, "error": str(exc)})
        self.running.discard(workflow_id)
        self._emit(workflow_id, "workflow.completed", {"project_id": project_id})

    async def _wait_for_approval(self, approval_id: str):
        while True:
            db = SessionLocal()
            approval = db.get(Approval, approval_id)
            status = approval.status if approval else "rejected"
            db.close()
            if status != "pending":
                if status in ("rejected", "revision"):
                    raise RuntimeError(f"Human decision: {status}")
                return
            await asyncio.sleep(1)

    async def _run_agent(self, agent: dict, title: str, description: str) -> str:
        mock = os.getenv("MOCK_MODE", "").lower() == "true"
        if not mock:
            api_key = os.getenv("OPENAI_API_KEY", "")
            if api_key:
                base = os.getenv("OPENAI_BASE_URL", "https://api.openai.com/v1").rstrip("/")
                model = os.getenv("OPENAI_MODEL", "gpt-4o-mini")
                async with httpx.AsyncClient(timeout=120) as client:
                    response = await client.post(
                        f"{base}/chat/completions",
                        headers={"Authorization": f"Bearer {api_key}"},
                        json={
                            "model": model,
                            "messages": [
                                {"role": "system", "content": agent["instructions"]},
                                {"role": "user", "content": f"Project: {title}\n\nRequest:\n{description}"},
                            ],
                            "temperature": 0.2,
                        },
                    )
                    response.raise_for_status()
                    data = response.json()
                    return data["choices"][0]["message"]["content"]
        return (
            f"# {agent['name']} — {title}\n\n"
            f"## Phase {agent['phase']} deliverable\n\n"
            f"Request reviewed: {description}\n\n"
            "Execution status: completed in explicitly labeled local testing mode.\n"
            "Configure OPENAI_API_KEY or Azure/local provider settings to enable live model execution."
        )


def re_safe(value: str) -> str:
    import re
    return re.sub(r"[^A-Za-z0-9_-]+", "-", value).strip("-") or "project"
