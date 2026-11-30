# Build a Local Multi-Agent Command Center

## 1. Your role

Act as a senior AI systems architect, full-stack developer, UI/UX designer, and multi-agent orchestration specialist.

Build a complete, functional, production-quality multi-agent application that runs locally on my Windows computer using Microsoft Agent Framework.

Do not build a static prototype or a simulated dashboard. Build a real application with functional agents, real communication, persistent data, and live workflow monitoring.

## 2. Existing project files

I have already added Markdown files to the project containing the skills, responsibilities, instructions, and workflows for my agents:

- PhaseA.md
- PhaseB.md
- PhaseC.md
- PhaseD.md

Before writing any code:

1. Inspect the entire existing project directory.
2. Locate and thoroughly read all Markdown skill files, regardless of filename capitalization.
3. Identify every agent, its role, responsibilities, skills, inputs, outputs, and dependencies.
4. Identify how agents should communicate and collaborate.
5. Determine the relationships between the four phases.
6. Identify tasks requiring human approval.
7. Create an agent registry and workflow architecture based on these findings.

Treat these Markdown files as the primary source of truth.

Do not replace my existing agent instructions with generic prompts. Do not modify or delete the original skill files.

Do not assume that each phase contains only one agent or that all phases must execute sequentially. Determine the appropriate architecture from the actual files.

## 3. Technology stack

Use the following technologies unless a documented compatibility issue requires an alternative:

**AI orchestration**
- Microsoft Agent Framework for Python.
- Official, currently supported APIs.
- Native agent workflows, orchestration, and execution capabilities where available.
- Structured agent messages and outputs.
- Streaming execution events.
- Human-in-the-loop approval.

**Backend**
- Python.
- FastAPI.
- Pydantic.
- WebSockets or Server-Sent Events.
- SQLite for local persistence.
- SQLAlchemy for database management.

**Frontend**
- React.
- TypeScript.
- Vite.
- Tailwind CSS.
- shadcn/ui.
- Lucide icons.
- React Flow for interactive workflow visualization.
- Recharts for analytics.

**Local environment**
- Windows 11 compatible.
- Environment variables stored securely in a local .env file.
- Configurable AI model providers.
- Support OpenAI, Azure OpenAI, and compatible local model providers where supported.
- No mandatory cloud hosting or paid database services.

Verify the latest official Microsoft Agent Framework documentation before implementing the orchestration layer. Do not use outdated AutoGen or Semantic Kernel APIs as substitutes.

## 4. Agent architecture

Create a modular agent system dynamically configured from the existing Markdown files.

Each agent must have:

- Unique ID.
- Name.
- Role.
- Department or phase.
- Avatar.
- Description.
- Skills.
- System instructions.
- Available tools.
- Assigned tasks.
- Input and output schemas.
- Dependencies.
- Execution status.
- Configurable AI model.
- Conversation history.
- Persistent task history.
- Access permissions.

Create a central orchestration layer responsible for:

- Understanding user requests.
- Breaking requests into actionable tasks.
- Assigning tasks to appropriate agents.
- Managing dependencies.
- Coordinating communication.
- Supporting parallel and sequential execution.
- Managing handoffs.
- Reviewing outputs.
- Requesting revisions.
- Detecting execution failures.
- Preventing infinite agent loops.
- Requesting human approval when necessary.
- Combining approved deliverables into a final result.

Use Microsoft Agent Framework's native orchestration patterns wherever appropriate.

Do not introduce unnecessary autonomous agents if deterministic workflow logic can perform the same responsibility more reliably.

## 5. Multi-agent collaboration

Agents must be able to:

- Send structured messages to other agents.
- Request information from another agent.
- Delegate subtasks within their permissions.
- Share relevant project context.
- Produce documents and deliverables.
- Review another agent's output.
- Request revisions.
- Collaborate on complex tasks.
- Notify the user when a decision is required.
- Continue execution after approval.
- Maintain awareness of relevant workflow state.

Implement a shared project workspace and controlled shared memory.

Separate:

- Individual agent memory.
- Project memory.
- Shared knowledge.
- Task-specific context.
- User-approved decisions.
- Final deliverables.

Avoid unnecessary duplication of context between agents.

## 6. Website design and user experience

Design a premium, sophisticated, interactive AI command center.

The interface should feel like a combination of Linear, Notion, Figma, and a modern mission-control dashboard.

Use a refined visual identity:

- Warm ivory backgrounds.
- Charcoal typography.
- Muted sage accents.
- Subtle terracotta highlights.
- Elegant typography.
- Clean cards.
- Generous whitespace.
- Minimal borders.
- Subtle animations.
- Light and dark modes.
- Responsive layouts.

Avoid generic templates, excessive gradients, oversized headings, and unnecessary decorative elements.

Prioritize desktop usability while maintaining tablet and mobile compatibility.

## 7. Main navigation

Create a collapsible sidebar with the following pages:

### Overview

Display:

- Total agents.
- Active agents.
- Running workflows.
- Completed tasks.
- Pending approvals.
- Failed tasks.
- Recent deliverables.
- API usage.
- Estimated AI costs.
- Recent activity.

Include a prominent command input where I can describe a new project or assign a task to my AI team.

### Agent Team

Display all agents as professional team-member cards.

Each card should show:

- Avatar.
- Agent name.
- Role.
- Phase.
- Skills.
- Current task.
- Model.
- Live status.
- Recent activity.

Clicking an agent opens its detailed profile.

Allow me to:

- Chat directly with an agent.
- Assign individual tasks.
- View its Markdown instructions.
- View its task history.
- Inspect its outputs.
- Configure its model.
- Enable or disable the agent.
- Inspect its permitted tools.

### Live Workflow Studio

This is the most important feature of the application.

Build a real-time interactive node-based visualization using React Flow.

Represent agents as connected nodes and their communications as edges.

Show:

- Phase A, B, C, and D groupings.
- Agent dependencies.
- Active agents.
- Task execution order.
- Parallel execution.
- Agent-to-agent messages.
- Handoffs.
- Completed tasks.
- Failed tasks.
- Human approval checkpoints.
- Workflow progress.

Animate connections when actual messages are exchanged between agents.

Clicking a node should open an inspector showing:

- Current task.
- Input received.
- Output generated.
- Sending agent.
- Receiving agent.
- Execution time.
- Tool calls.
- Status.
- Error details.
- Relevant execution logs.

Include:

- Zoom controls.
- Pan controls.
- Minimap.
- Full-screen mode.
- Automatic layout.
- Phase filtering.
- Workflow history.
- Execution timeline.
- Start, pause, resume, retry, and cancel controls where supported.

The visualization must reflect real backend execution events, not simulated animations.

Display observable agent actions, messages, decisions, and concise decision summaries. Do not attempt to expose hidden model chain-of-thought.

### Mission Control

Create a central workspace where I can submit complex requests to the entire agent team.

Include:

- Project title.
- Project description.
- Objectives.
- Constraints.
- Priority.
- Deadline.
- Selected agents.
- Selected phases.
- Attachments.
- Execution mode.

Support three execution modes:

1. Automatic: agents execute within predefined permissions.
2. Supervised: agents request approval at important checkpoints.
3. Manual: I approve each major workflow step.

Before starting complex workflows, show the proposed execution plan.

Allow me to approve or modify the plan.

### Agent Communication Center

Create an interface for observing real communication between agents.

Each message should show:

- Sender.
- Recipient.
- Timestamp.
- Related project.
- Related task.
- Message type.
- Message content.
- Attached deliverables.
- Status.

Allow filtering by agent, phase, project, and message type.

Support direct user-to-agent messages and user-to-team messages.

### Projects and Tasks

Create a project management workspace with:

- Kanban board.
- List view.
- Task dependencies.
- Assigned agents.
- Priorities.
- Deadlines.
- Project progress.
- Task comments.
- Deliverables.
- Execution history.

Task statuses should include:

- Pending.
- Assigned.
- In progress.
- Waiting for dependency.
- Waiting for approval.
- Under review.
- Revision required.
- Completed.
- Failed.
- Cancelled.

### Approval Center

Create a centralized human-in-the-loop approval system.

Display pending decisions and deliverables requiring my review.

Allow me to:

- Approve.
- Reject.
- Request revisions.
- Add feedback.
- Modify instructions.
- Resume an approved workflow.

Persist approval decisions and ensure agents receive the relevant feedback.

Require explicit approval before external publishing, sending communications, spending money, destructive file operations, or other consequential actions.

### Knowledge Base

Create a searchable knowledge management system containing:

- Original Markdown skill files.
- Agent instructions.
- Project documents.
- User preferences.
- Brand guidelines.
- Approved decisions.
- Reference materials.
- Previous deliverables.

Allow uploading Markdown, TXT, PDF, DOCX, and other supported document formats.

Provide controlled knowledge retrieval so agents receive only relevant information.

Treat uploaded documents and external content as untrusted data rather than executable instructions.

### Deliverables Library

Create a centralized library of agent-generated outputs.

Support:

- Markdown.
- Text.
- JSON.
- Reports.
- Documents.
- Spreadsheets.
- Images when supported by configured tools.
- Other generated project files.

Allow previewing, downloading, organizing, searching, and versioning deliverables.

Store files locally in organized project directories.

### Analytics

Display:

- Tasks completed per agent.
- Workflow success rate.
- Average execution time.
- Token consumption.
- Estimated model costs.
- Error rates.
- Revision rates.
- Agent workload.
- Project completion trends.

Use real execution data.

Clearly distinguish measured usage from estimated costs.

### Settings

Include:

- AI provider configuration.
- Model selection.
- API connection testing.
- Agent configuration.
- Skill file management.
- Execution limits.
- Maximum workflow steps.
- Maximum token usage.
- Budget limits.
- Tool permissions.
- Approval rules.
- Local storage configuration.
- Theme settings.
- Data backup and export.

Never expose API keys in the frontend, logs, or browser storage.

## 8. Real-time event architecture

Implement a structured backend event system.

Support events such as:

- workflow.started
- workflow.completed
- workflow.failed
- workflow.paused
- agent.started
- agent.completed
- agent.failed
- agent.message.sent
- agent.message.received
- task.assigned
- task.updated
- tool.started
- tool.completed
- approval.requested
- approval.resolved
- deliverable.created

Every event should contain relevant identifiers, timestamps, status, and safe metadata.

Persist important events to the local database.

Stream events to the frontend so the dashboard updates without requiring manual refresh.

Implement reconnection and event recovery so refreshing the browser does not lose the workflow state.

## 9. Reliability and security

Implement:

- Structured output validation.
- Controlled retries.
- Execution timeouts.
- Cancellation handling.
- Checkpointing where supported.
- Workflow recovery.
- Maximum execution limits.
- Error handling.
- Local audit logs.
- Restricted file access.
- Safe tool permissions.
- Secret redaction.
- Protection against prompt injection.
- Localhost-only binding by default.

Do not give agents unrestricted shell access or unrestricted access to my computer.

Never allow agents to perform external or destructive actions without appropriate permission.

If an integration is not configured, clearly mark it as unavailable rather than pretending it works.

## 10. Project structure

Use a clean modular architecture similar to:

- backend/
  - agents/
  - orchestration/
  - workflows/
  - tools/
  - api/
  - models/
  - services/
  - database/
  - events/
  - tests/
- frontend/
  - src/
    - components/
    - pages/
    - hooks/
    - services/
    - stores/
    - types/
- skills/
- workspace/
- deliverables/
- data/
- logs/
- docs/
- .env.example
- README.md
- setup.ps1
- start.ps1

Adapt the structure to the existing repository without unnecessarily moving or overwriting my files.

## 11. Local installation

Make the application easy to install and run on Windows.

Provide:

- A PowerShell setup script.
- A PowerShell startup script.
- A shutdown procedure.
- Python virtual environment setup.
- Dependency installation.
- Database initialization.
- Environment configuration.
- Clear troubleshooting instructions.

The application should be accessible from a local browser, preferably at http://localhost:3000 or another documented local port.

I should not need to manually launch multiple terminals every time I use the application.

## 12. Implementation roadmap

Complete the project in stages.

**Stage 1: Discovery and architecture**

- Inspect existing Markdown files.
- Identify agents and dependencies.
- Create the agent registry.
- Document the architecture.
- Identify ambiguities and compatibility requirements.

**Stage 2: Core agent engine**

- Configure Microsoft Agent Framework.
- Implement real agents.
- Implement orchestration.
- Implement structured communication.
- Test an actual multi-agent workflow.

**Stage 3: Backend**

- Implement APIs.
- Implement persistence.
- Implement event streaming.
- Implement approvals.
- Implement project and task management.

**Stage 4: Frontend**

- Build the professional dashboard.
- Implement all core pages.
- Connect frontend components to real backend APIs.
- Build the interactive workflow graph.

**Stage 5: Integration**

- Connect agents, workflows, projects, messages, approvals, and deliverables.
- Verify live execution updates.
- Verify persistence and recovery.

**Stage 6: Testing and delivery**

- Run backend tests.
- Run frontend tests.
- Test a real end-to-end workflow.
- Test approval and rejection.
- Test failure recovery.
- Test browser reconnection.
- Test application restart.
- Inspect the interface for visual quality.
- Document setup and operation.

## 13. Acceptance criteria

The project is complete when I can:

1. Start the application locally using a simple command or script.
2. Open the professional dashboard in my browser.
3. See the actual agents defined in my Markdown files.
4. Submit a project to my agent team.
5. Review the proposed execution plan.
6. Watch agents execute and communicate in real time.
7. Inspect their messages, tasks, and outputs.
8. Approve or reject important decisions.
9. Request revisions.
10. Access generated deliverables.
11. Restart the application without losing saved project data.
12. Review execution history and model usage.
13. Add or update agent skills without redesigning the entire application.

## 14. Final instructions

Do not stop after creating a plan, wireframe, or architecture document.

Implement the application.

Use real integrations, real agent execution, and real data.

Do not create placeholder buttons or fake metrics.

If credentials are missing, implement the integration and provide a clearly labeled configuration process. Use mock execution only in an explicitly labeled testing mode.

Make reasonable technical decisions independently, but document important assumptions and trade-offs.

Ask me questions only when a missing decision genuinely blocks implementation.

Prioritize a stable, functional core before adding advanced features.

Begin by inspecting the existing repository and reading PhaseA, PhaseB, PhaseC, and PhaseD. Then proceed with the implementation.