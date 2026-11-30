import React, { useEffect, useMemo, useState } from "react";
import { createRoot } from "react-dom/client";
import ReactFlow, { Background, Controls, MiniMap } from "reactflow";
import "reactflow/dist/style.css";
import {
  Activity, Archive, Bot, CheckCircle2, Clock3, FolderKanban,
  LayoutDashboard, MessageSquare, Settings, Workflow, XCircle
} from "lucide-react";
import "./styles.css";

type Agent = { id:string; name:string; role:string; phase:string; avatar:string; description:string; skills:string[]; status:string; model:string; enabled:boolean };
type Task = { id:string; project_id:string; agent_id:string; title:string; status:string; output:string; error:string };
type Approval = { id:string; project_id:string; title:string; status:string; deliverable:string };
type Project = { id:string; title:string; description:string; status:string; mode:string; plan:string };

const API = "http://127.0.0.1:8000";
const nav = [
  ["Overview", LayoutDashboard], ["Agent Team", Bot], ["Live Workflow", Workflow],
  ["Mission Control", Activity], ["Communication", MessageSquare],
  ["Projects", FolderKanban], ["Approvals", CheckCircle2], ["Deliverables", Archive], ["Settings", Settings]
] as const;

async function get<T>(path:string): Promise<T> {
  const response = await fetch(API + path);
  if (!response.ok) throw new Error(await response.text());
  return response.json();
}

function App() {
  const [page,setPage] = useState("Overview");
  const [agents,setAgents] = useState<Agent[]>([]);
  const [tasks,setTasks] = useState<Task[]>([]);
  const [approvals,setApprovals] = useState<Approval[]>([]);
  const [projects,setProjects] = useState<Project[]>([]);
  const [events,setEvents] = useState<any[]>([]);
  const [theme,setTheme] = useState("light");

  async function refresh() {
    const [a,t,p,ap] = await Promise.all([get<Agent[]>("/api/agents"),get<Task[]>("/api/tasks"),get<Project[]>("/api/projects"),get<Approval[]>("/api/approvals")]);
    setAgents(a); setTasks(t); setProjects(p); setApprovals(ap);
  }

  useEffect(() => { refresh(); const timer=setInterval(refresh,2000); return()=>clearInterval(timer); },[]);
  useEffect(() => {
    const source = new EventSource(API + "/api/events/stream");
    source.onmessage = (e) => setEvents(v => [...v.slice(-99), JSON.parse(e.data)]);
    return () => source.close();
  },[]);

  const active = tasks.filter(t=>t.status==="in_progress").length;
  const completed = tasks.filter(t=>t.status==="completed").length;
  const failed = tasks.filter(t=>t.status==="failed").length;

  return <div className={theme==="dark"?"app dark":"app"}>
    <aside className="sidebar">
      <div className="brand"><div className="brand-mark">IZ</div><div><strong>Interior Zone</strong><span>Command Center</span></div></div>
      <nav>{nav.map(([label,Icon])=> <button key={label} className={page===label?"active":""} onClick={()=>setPage(label)}><Icon size={17}/>{label}</button>)}</nav>
      <button className="theme" onClick={()=>setTheme(theme==="light"?"dark":"light")}>{theme==="light"?"Dark":"Light"} mode</button>
    </aside>
    <main>
      <header><div><span className="eyebrow">COMMAND CENTER</span><h1>{page}</h1></div><div className="status-pill"><span/> Systems operational</div></header>
      {page==="Overview" && <Overview projects={projects} active={active} completed={completed} failed={failed} approvals={approvals.length} refresh={refresh}/>}
      {page==="Agent Team" && <AgentTeam agents={agents}/>}
      {page==="Live Workflow" && <WorkflowPage agents={agents} tasks={tasks} events={events}/>}
      {page==="Mission Control" && <MissionControl refresh={refresh}/>}
      {page==="Communication" && <Communication/>}
      {page==="Projects" && <ProjectsPage projects={projects} tasks={tasks}/>}
      {page==="Approvals" && <Approvals approvals={approvals} refresh={refresh}/>}
      {page==="Deliverables" && <Deliverables />}
      {page==="Settings" && <SettingsPage/>}
    </main>
  </div>;
}

function Metric({label,value,icon:Icon}:{label:string,value:number,icon:any}) {
  return <div className="metric"><div><span>{label}</span><strong>{value}</strong></div><div className="metric-icon"><Icon size={19}/></div></div>;
}

function Overview({projects,active,completed,failed,approvals,refresh}:{projects:Project[],active:number,completed:number,failed:number,approvals:number,refresh:()=>void}) {
  const [title,setTitle]=useState(""); const [description,setDescription]=useState("");
  async function submit(e:React.FormEvent) { e.preventDefault(); await fetch(API+"/api/projects",{method:"POST",headers:{'Content-Type':'application/json'},body:JSON.stringify({title,description,mode:"supervised"})}); setTitle(""); setDescription(""); refresh(); }
  return <>
    <section className="metrics"><Metric label="Active agents" value={active} icon={Bot}/><Metric label="Completed tasks" value={completed} icon={CheckCircle2}/><Metric label="Pending approvals" value={approvals} icon={Clock3}/><Metric label="Failed tasks" value={failed} icon={XCircle}/></section>
    <section className="grid-2"><form className="panel command" onSubmit={submit}><span className="eyebrow">NEW PROJECT</span><h2>What should the team work on?</h2><input value={title} onChange={e=>setTitle(e.target.value)} placeholder="Project title" required/><textarea value={description} onChange={e=>setDescription(e.target.value)} placeholder="Describe the brief, goals, constraints, and required deliverables…" required/><button className="primary">Create & execute</button></form><div className="panel"><span className="eyebrow">RECENT PROJECTS</span><h2>Workspace</h2>{projects.length?projects.map(p=><div className="row" key={p.id}><div className="avatar sage">IZ</div><div><strong>{p.title}</strong><span>{p.status}</span></div></div>):<p className="empty">No projects yet.</p>}</div></section>
  </>;
}

function AgentTeam({agents}:{agents:Agent[]}) {
  return <section className="agent-grid">{agents.map(a=><article className="agent-card" key={a.id}><div className="agent-head"><div className="avatar">{a.avatar}</div><span className="live"><i/> {a.status}</span></div><h3>{a.name}</h3><p>{a.role}</p><span className="phase">Phase {a.phase}</span><div className="skills">{a.skills.slice(0,3).map(s=><span key={s}>{s}</span>)}</div><div className="model">Model <strong>{a.model}</strong></div></article>)}</section>;
}

function WorkflowPage({agents,tasks,events}:{agents:Agent[],tasks:Task[],events:any[]}) {
  const nodes = useMemo(()=>agents.map((a,i)=>({id:a.id,position:{x:110+(i%2)*280,y:70+Math.floor(i/2)*220},data:{label:`${a.name}\nPhase ${a.phase}`},style:{border:'1px solid #d8d4c8',borderRadius:14,padding:12,background:tasks.some(t=>t.agent_id===a.id&&t.status==='in_progress')?'#dfe9df':'#fffdf8',width:220}})),[agents,tasks]);
  const edges = useMemo(()=>agents.slice(0,-1).map((a,i)=>({id:`${a.id}-${agents[i+1].id}`,source:a.id,target:agents[i+1].id,animated:true})),[agents]);
  return <section className="workflow-grid"><div className="flow-panel"><ReactFlow nodes={nodes} edges={edges} fitView><Background/><Controls/><MiniMap/></ReactFlow></div><div className="panel timeline"><span className="eyebrow">EXECUTION TIMELINE</span>{events.length?events.slice(-12).reverse().map((e,i)=><div className="event" key={i}><span>{e.type}</span><small>{new Date(e.created_at).toLocaleTimeString()}</small></div>):<p className="empty">Waiting for workflow events.</p>}</div></section>;
}

function MissionControl({refresh}:{refresh:()=>void}) {
  const [title,setTitle]=useState(""); const [description,setDescription]=useState(""); const [mode,setMode]=useState("supervised");
  async function start(){await fetch(API+"/api/projects",{method:"POST",headers:{'Content-Type':'application/json'},body:JSON.stringify({title,description,mode})}); setTitle(""); setDescription(""); refresh();}
  return <div className="mission"><div className="panel"><span className="eyebrow">MISSION BRIEF</span><input value={title} onChange={e=>setTitle(e.target.value)} placeholder="Project title"/><textarea value={description} onChange={e=>setDescription(e.target.value)} placeholder="Objectives, constraints, deliverables, deadline…"/><div className="mode-row">{["automatic","supervised","manual"].map(m=><button className={mode===m?"mode selected":"mode"} onClick={()=>setMode(m)} key={m}>{m}</button>)}</div><button className="primary" onClick={start}>Propose execution plan</button></div><div className="panel"><span className="eyebrow">PROPOSED PLAN</span><ol className="plan"><li><b>Phase A</b><span>Brief and requirements analysis</span></li><li><b>Phase B</b><span>Space planning concepts</span></li><li><b>Phase C</b><span>Moodboard prompt specifications</span></li><li><b>Phase D</b><span>Design analysis and final prompts</span></li></ol></div></div>;
}

function Communication() {
  const [messages,setMessages]=useState<any[]>([]);
  useEffect(()=>{get<any[]>("/api/messages").then(setMessages)},[]);
  return <div className="panel"><span className="eyebrow">TEAM CHANNEL</span><div className="chat">{messages.length?messages.map(m=><div className="message" key={m.id}><b>{m.sender}</b><p>{m.content}</p></div>):<p className="empty">No team messages yet.</p>}</div></div>;
}

function ProjectsPage({projects,tasks}:{projects:Project[],tasks:Task[]}) {
  return <section className="projects">{projects.map(p=><div className="panel" key={p.id}><span className="eyebrow">PROJECT</span><h3>{p.title}</h3><p>{p.description}</p><div className="task-list">{tasks.filter(t=>t.project_id===p.id).map(t=><div className="task" key={t.id}><span>{t.title}</span><b>{t.status}</b></div>)}</div></div>)}</section>;
}

function Approvals({approvals,refresh}:{approvals:Approval[],refresh:()=>void}) {
  async function decide(id:string,status:string){await fetch(API+"/api/approvals/"+id,{method:"POST",headers:{'Content-Type':'application/json'},body:JSON.stringify({status,feedback:""})}); refresh();}
  return <section>{approvals.length?approvals.map(a=><article className="approval panel" key={a.id}><div><span className="eyebrow">{a.status}</span><h3>{a.title}</h3><pre>{a.deliverable.slice(0,700)}</pre></div>{a.status==="pending"&&<div className="approval-actions"><button className="primary" onClick={()=>decide(a.id,"approved")}>Approve</button><button onClick={()=>decide(a.id,"revision")}>Request revision</button><button className="danger" onClick={()=>decide(a.id,"rejected")}>Reject</button></div>}</article>):<div className="panel empty">No approval decisions pending.</div>}</section>;
}

function Deliverables() {
  const [items,setItems]=useState<any[]>([]);
  useEffect(()=>{get<any[]>("/api/deliverables").then(setItems)},[]);
  return <section className="deliverables">{items.length?items.map(d=><article className="panel" key={d.id}><span className="eyebrow">MARKDOWN</span><h3>{d.title}</h3><p>{d.file_path}</p><button onClick={()=>navigator.clipboard.writeText(d.content)}>Copy content</button></article>):<div className="panel empty">No deliverables created.</div>}</section>;
}

function SettingsPage() {
  return <div className="settings panel"><span className="eyebrow">PROVIDER CONFIGURATION</span><label>Provider<select><option>OpenAI-compatible</option><option>Azure OpenAI</option><option>Local model</option></select></label><label>Model<input defaultValue="gpt-4o-mini"/></label><label>Maximum workflow steps<input type="number" defaultValue="100"/></label><p>API keys are read from the server .env file and are never sent to the browser.</p></div>;
}

createRoot(document.getElementById("root")!).render(<App/>);
