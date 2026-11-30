# AgentsTeam Command Center

AgentsTeam is a local web app for trying out the four interior-design assistants described in the project's phase instructions. You can submit a project brief, see work move through the phases, review generated outputs, and approve or reject checkpoints.

The app runs on your Windows computer. Projects, task history, events, and approvals are saved in a local SQLite database. Generated files are saved in your local `deliverables` folder.

## See the app

These are screenshots captured from the running application:

<p align="center">
  <img src="docs/screenshots/mission-control.png" alt="Mission Control: enter a project brief, choose an execution mode, and review the proposed phase plan" width="82%">
</p>

<p align="center">
  <img src="docs/screenshots/agent-team.png" alt="Agent Team: the four phase assistants and their current status" width="82%">
</p>

## What the four phases do

The assistants are loaded from the Markdown instructions in `info/`:

| Phase | Assistant | Main purpose |
| --- | --- | --- |
| A | Brief-to-design analysis | Turn a completed brief, plan, and drawings into a design direction and space-by-space moodboard prompts. |
| B | Space planning | Produce 2D furniture-planning concepts and, when requested, prompts for a plan. |
| C | Moodboard prompt generator | Create prompts for moodboard and material-board images. |
| D | Interior design analyzer | Analyze an uploaded interior image using design elements and principles. |

The original instruction files are included unchanged. The current workflow runs enabled phases in order and stores each phase's response as a task and deliverable.

## What you can do in the app

- **Overview:** Start a project and see its tasks, approvals, and recent activity.
- **Agent Team:** See the assistants and their phase instructions.
- **Live Workflow:** Watch workflow events as they arrive.
- **Mission Control:** Choose an execution mode and review the proposed phase outline.
- **Projects:** Browse projects and task statuses.
- **Approvals:** Approve, reject, or request a revision for an output.
- **Deliverables:** Browse generated outputs and copy their contents.
- **Communication:** View messages recorded in the workspace.

### Execution modes

- **Automatic:** Continue between phases without pausing for an approval.
- **Supervised:** Pause for a decision after each phase output.
- **Manual:** Also pause for approval at each phase output.

Supervised and manual work can remain waiting until you resolve the pending approval in the Approval Center.

## Install and start (Windows)

### 1. Install prerequisites

Install:

- Windows 11
- Python 3.11 or newer
- Node.js LTS (includes npm)
- Git is optional unless you plan to work with the source repository

### 2. Set up the app

Open PowerShell in the project folder and run:

```powershell
.\setup.ps1
```

The setup script creates a Python virtual environment, installs backend and frontend dependencies, builds the frontend, and creates `.env` from `.env.example` if `.env` does not already exist.

If PowerShell says script execution is disabled, open PowerShell in the project folder and run:

```powershell
powershell -ExecutionPolicy Bypass -File .\setup.ps1
```

### 3. Configure an AI provider

Open `.env` in a text editor. Add a provider API key and configure the provider's OpenAI-compatible chat-completions endpoint and model. For example, for Groq:

```dotenv
AI_PROVIDER=groq
OPENAI_API_KEY=your-provider-key
OPENAI_BASE_URL=https://api.groq.com/openai/v1
OPENAI_MODEL=your-available-model-id
MOCK_MODE=false
```

Use the model ID shown as available in your provider account. Provider names and model availability can change; consult the provider's own dashboard if a model is rejected.

For OpenAI, the default endpoint in `.env.example` is `https://api.openai.com/v1`. The account must have API access and available quota/billing. A key can authenticate successfully while model requests still fail with an insufficient-quota error.

Keep `.env` private. Do not paste API keys into source files, screenshots, issue trackers, or chat. `.env` is excluded by `.gitignore`; `.env.example` contains placeholders only. If a key has been shared or exposed, revoke it with the provider and create a replacement.

To run without paid model calls, set `MOCK_MODE=true`. This is a clearly labeled testing mode and produces sample outputs; it is not real AI execution.

### 4. Start and open the app

Run:

```powershell
.\start.ps1
```

The script opens the app in your browser and starts the backend and frontend in separate PowerShell windows.

- Dashboard: [http://localhost:3000](http://localhost:3000)
- Backend health: [http://127.0.0.1:8000/api/health](http://127.0.0.1:8000/api/health)
- API reference: [http://127.0.0.1:8000/docs](http://127.0.0.1:8000/docs)

To stop the app, close the two PowerShell windows started by `start.ps1`.

## How to start a project

1. Open **Overview** or **Mission Control**.
2. Enter a short title and describe the design request, goals, constraints, and expected outputs.
3. Choose an execution mode.
4. Start the project.
5. Watch progress in **Live Workflow** or review tasks in **Projects**.
6. If the workflow pauses, open **Approvals** and approve, reject, or request a revision.
7. Find generated output in **Deliverables**. Files are also written under `deliverables/`.

For the best results, include the information the relevant phase instructions require. For example, design analysis expects a brief, a space plan, and architectural drawings; space planning requires a top-view floor plan and client brief. The app does not currently enforce these inputs before starting a project, so include them in your brief/context when available.

## Where your data is stored

- `data/agents_team.db` — local projects, tasks, approvals, deliverables metadata, messages, and workflow events.
- `deliverables/` — generated Markdown files organized by project.
- `.env` — private provider configuration and API key.

These local data folders and `.env` are excluded from Git. Back them up separately if you need to preserve them; they are not uploaded to the repository.

## Troubleshooting

### The dashboard does not open

- Confirm the frontend process is running in its PowerShell window.
- Try `http://localhost:3000` directly.
- If port 3000 is already in use, stop the other process using it and run `start.ps1` again.

### The dashboard says the backend is unavailable

- Confirm the backend process is running.
- Open `http://127.0.0.1:8000/api/health`. A healthy backend returns `{"status":"ok", ...}`.
- Make sure port 8000 is not already occupied.

### AI requests fail

- Check that `.env` has the correct key, endpoint, and an available model ID.
- Restart the backend after editing `.env`; environment settings are read when the server starts.
- An authentication error usually means the key or endpoint is incorrect. An insufficient-quota error means the provider accepted the key but the account has no usable quota/billing.
- If using a local provider, make sure it is running and exposes the configured OpenAI-compatible endpoint.

### Setup or npm commands fail

- Confirm Python and Node.js are installed. After installing Node.js, close and reopen PowerShell so PATH changes are loaded.
- Run `npm.cmd install` and `npm.cmd run build` from the `frontend` folder if PowerShell blocks the `npm` script.

## Current scope and limitations

This is a local working foundation, not yet every feature described in the original roadmap. Today, the app executes the four configured phases in sequence; it does not yet pass one phase's output as structured input to the next, run phases in parallel, support file uploads, or provide full agent-to-agent collaboration. The workflow plan shown in Mission Control is an outline, not a plan generated by an AI planner. Analytics, provider settings, and several workspace pages are basic.

The backend uses a direct OpenAI-compatible chat-completions request for live model calls. The included `agent-framework` package is not yet wired into execution. Do not treat the current application as a production deployment: it is intended for local use, and should not be exposed to a public network.

## For developers

Backend tests:

```powershell
.\.venv\Scripts\python.exe -m pytest backend\tests -q
```

Build the frontend:

```powershell
Set-Location frontend
npm run build
```

The backend binds to `127.0.0.1:8000`; the Vite development server binds to `127.0.0.1:3000`.
