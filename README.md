# AgentsTeam Command Center

Local Windows application for running the four interior-design skills in `phaseA.md` through `phaseD.md` as a persistent, observable agent workflow.

## Requirements

- Windows 11
- Python 3.11+
- Node.js LTS

## Setup

```powershell
.\setup.ps1
```

Copy or edit `.env.example` to `.env`. Add `OPENAI_API_KEY` for live OpenAI-compatible execution, or set `MOCK_MODE=true` for explicit local testing mode. The server never exposes credentials to the browser.

## Start

```powershell
.\start.ps1
```

Open `http://localhost:3000`. The API is available at `http://127.0.0.1:8000`.

## Agent registry

The registry dynamically loads the Markdown files at startup:

- Phase A: brief-to-design-analysis
- Phase B: Space Planning Workflow
- Phase C: Moodboard Prompt Generator
- Phase D: Interior Design Elements & Principles Analyzer

## Execution and approvals

Supervised and manual workflows pause at human approvals. Automatic mode continues without review checkpoints. Destructive or external actions are not exposed in the local tool set.

Data persists in `data/agents_team.db`; generated files are written beneath `deliverables/`.
