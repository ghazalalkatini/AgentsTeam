from pathlib import Path
import re


ROOT = Path(__file__).resolve().parent.parent


def read_markdown(filename: str) -> str:
    for path in (ROOT / filename, ROOT / "info" / filename):
        if path.exists():
            return path.read_text(encoding="utf-8")
    return ""


def parse_agent(filename: str, phase: str) -> dict:
    text = read_markdown(filename)
    name_match = re.search(r"^name:\s*(.+)$", text, re.MULTILINE)
    description_match = re.search(r"^description:\s*>?\s*(.+)$", text, re.MULTILINE)
    name = name_match.group(1).strip() if name_match else filename.replace(".md", "")
    description = description_match.group(1).strip() if description_match else name
    role_match = re.search(r"(?:You are|Your role:|A |An )([^.\n]+)", text)
    role = role_match.group(1).strip() if role_match else name
    return {
        "id": filename.lower().replace(".md", ""),
        "name": name,
        "role": role,
        "phase": phase,
        "avatar": name[:2].upper(),
        "description": description,
        "skills": [name],
        "instructions": text,
        "tools": ["knowledge_base", "deliverable_writer"],
        "tasks": [],
        "dependencies": [],
        "status": "idle",
        "model": "configured",
        "enabled": True,
    }


AGENTS = [
    parse_agent("phaseA.md", "A"),
    parse_agent("phaseB.md", "B"),
    parse_agent("phaseC.md", "C"),
    parse_agent("phaseD.md", "D"),
]
