from fastapi import FastAPI, HTTPException
from fastapi.middleware.cors import CORSMiddleware
from pydantic import BaseModel, Field
from ares_sim.engine import advance_turn, create_world
from ares_sim.models import WorldState
from ares_sim.warfare import StrategyState, advance_strategy, create_strategy, set_policy

app = FastAPI(title="ARES API", description="Fictional strategic simulation sandbox.", version="0.6.0")
app.add_middleware(
    CORSMiddleware,
    allow_origins=["http://localhost:5173", "http://127.0.0.1:5173"],
    allow_credentials=True, allow_methods=["*"], allow_headers=["*"],
)
runs: dict[str, WorldState] = {}
strategies: dict[str, StrategyState] = {}

class CreateRunRequest(BaseModel):
    seed: int = Field(default=42, ge=0, le=2**31 - 1)
    region_count: int = Field(default=18, ge=9, le=60)

class CreateStrategyRequest(BaseModel):
    seed: int = Field(default=42, ge=0, le=2**31 - 1)
    faction_count: int = Field(default=3, ge=2, le=5)

class PolicyRequest(BaseModel):
    faction_id: str
    policy: str

@app.get("/api/health")
def health():
    return {"status":"operational","system":"ARES","version":"0.3.0","modules":["THEATRE","LEGION","ORACLE","CHRONICLE"]}

@app.post("/api/runs")
def create_run(payload: CreateRunRequest):
    world = create_world(payload.seed, payload.region_count)
    runs[world.run_id] = world
    return world.to_dict()

@app.get("/api/runs/{run_id}")
def get_run(run_id: str):
    world = runs.get(run_id)
    if not world:
        raise HTTPException(status_code=404, detail="Simulation run not found")
    return world.to_dict()

@app.post("/api/runs/{run_id}/advance")
def advance(run_id: str):
    world = runs.get(run_id)
    if not world:
        raise HTTPException(status_code=404, detail="Simulation run not found")
    advance_turn(world)
    return world.to_dict()

@app.get("/api/runs")
def list_runs():
    return [{"run_id":w.run_id,"seed":w.seed,"turn":w.turn,"status":w.status} for w in runs.values()]

@app.post("/api/strategy")
def new_strategy(payload: CreateStrategyRequest):
    state = create_strategy(payload.seed, payload.faction_count)
    strategies[state.run_id] = state
    return state.to_dict()

@app.get("/api/strategy/{run_id}")
def get_strategy(run_id: str):
    state = strategies.get(run_id)
    if not state:
        raise HTTPException(status_code=404, detail="Strategic simulation not found")
    return state.to_dict()

@app.post("/api/strategy/{run_id}/advance")
def advance_strategy_run(run_id: str):
    state = strategies.get(run_id)
    if not state:
        raise HTTPException(status_code=404, detail="Strategic simulation not found")
    advance_strategy(state)
    return state.to_dict()

@app.put("/api/strategy/{run_id}/policy")
def update_strategy_policy(run_id: str, payload: PolicyRequest):
    state = strategies.get(run_id)
    if not state:
        raise HTTPException(status_code=404, detail="Strategic simulation not found")
    try:
        set_policy(state, payload.faction_id, payload.policy)
    except ValueError as exc:
        raise HTTPException(status_code=422, detail=str(exc)) from exc
    return state.to_dict()

from ares_sim.geopolitics import World as GeopoliticalWorld, advance as advance_geopolitical, create_world as create_geopolitical_world, create_treaty, form_alliance, impose_sanction, open_peace, set_policy as set_geopolitical_policy, recommend_policy

geopolitical_runs: dict[str, GeopoliticalWorld] = {}
class GeoCreateRequest(BaseModel):
    seed: int = Field(default=42, ge=0, le=2**31-1)
    nation_count: int = Field(default=5, ge=3, le=5)
class GeoMembersRequest(BaseModel):
    members: list[str] = Field(min_length=2, max_length=5)
    name: str = Field(min_length=2, max_length=64)
class GeoTreatyRequest(GeoMembersRequest):
    kind: str
class GeoSanctionRequest(BaseModel):
    issuer: str
    target: str
    intensity: float = Field(ge=0, le=100)
class GeoPeaceRequest(BaseModel):
    parties: list[str] = Field(min_length=2, max_length=4)
    mediator: str
class GeoPolicyRequest(BaseModel):
    nation_id: str
    policy: str

@app.post("/api/geopolitics")
def geo_create(payload: GeoCreateRequest):
    s=create_geopolitical_world(payload.seed,payload.nation_count); geopolitical_runs[s.run_id]=s; council=create_council(s); legion_councils[s.run_id]=council; save_world(s); save_council(s.run_id,council); return s.to_dict()
@app.get("/api/geopolitics/{run_id}")
def geo_get(run_id: str):
    s=get_geo_world(run_id)
    if not s: raise HTTPException(404,"Geopolitical world not found")
    save_world(s); return s.to_dict()
@app.post("/api/geopolitics/{run_id}/advance")
def geo_advance(run_id: str):
    s=get_geo_world(run_id)
    if not s: raise HTTPException(404,"Geopolitical world not found")
    advance_geopolitical(s); save_world(s); return s.to_dict()
@app.post("/api/geopolitics/{run_id}/alliances")
def geo_alliance(run_id: str,p: GeoMembersRequest):
    s=get_geo_world(run_id)
    if not s: raise HTTPException(404,"Geopolitical world not found")
    try: form_alliance(s,p.members,p.name)
    except ValueError as e: raise HTTPException(422,str(e)) from e
    save_world(s); return s.to_dict()
@app.post("/api/geopolitics/{run_id}/treaties")
def geo_treaty(run_id: str,p: GeoTreatyRequest):
    s=get_geo_world(run_id)
    if not s: raise HTTPException(404,"Geopolitical world not found")
    try: create_treaty(s,p.members,p.name,p.kind)
    except ValueError as e: raise HTTPException(422,str(e)) from e
    save_world(s); return s.to_dict()
@app.post("/api/geopolitics/{run_id}/sanctions")
def geo_sanction(run_id: str,p: GeoSanctionRequest):
    s=get_geo_world(run_id)
    if not s: raise HTTPException(404,"Geopolitical world not found")
    try: impose_sanction(s,p.issuer,p.target,p.intensity)
    except ValueError as e: raise HTTPException(422,str(e)) from e
    save_world(s); return s.to_dict()
@app.post("/api/geopolitics/{run_id}/peace-processes")
def geo_peace(run_id: str,p: GeoPeaceRequest):
    s=get_geo_world(run_id)
    if not s: raise HTTPException(404,"Geopolitical world not found")
    try: open_peace(s,p.parties,p.mediator)
    except ValueError as e: raise HTTPException(422,str(e)) from e
    save_world(s); return s.to_dict()
@app.put("/api/geopolitics/{run_id}/policy")
def geo_policy(run_id: str,p: GeoPolicyRequest):
    s=get_geo_world(run_id)
    if not s: raise HTTPException(404,"Geopolitical world not found")
    try: set_geopolitical_policy(s,p.nation_id,p.policy)
    except ValueError as e: raise HTTPException(422,str(e)) from e
    save_world(s); return s.to_dict()
@app.post("/api/geopolitics/{run_id}/recommend/{nation_id}")
def geo_recommend(run_id: str,nation_id: str):
    s=get_geo_world(run_id)
    if not s: raise HTTPException(404,"Geopolitical world not found")
    n=next((x for x in s.nations if x.id==nation_id),None)
    if not n: raise HTTPException(404,"Nation not found")
    return {"nation_id":nation_id,"recommended_policy":recommend_policy(n)}

from ares_sim.legion import LegionCouncil, create_council, evaluate_council, execute_council, council_from_dict
from ares_sim.chronicle import init_db, save_world, get_world_payload, world_from_dict, list_runs as chronicle_runs, list_snapshots, list_events, get_snapshot_payload, save_council, get_council_payload
import asyncio
from fastapi import WebSocket, WebSocketDisconnect
init_db()
def get_geo_world(run_id: str):
 world=geopolitical_runs.get(run_id)
 if world is None:
  payload=get_world_payload(run_id)
  if payload is not None: world=world_from_dict(payload); geopolitical_runs[run_id]=world
 return world
def get_legion_council(run_id: str,world):
 council=legion_councils.get(run_id)
 if council is None:
  payload=get_council_payload(run_id); council=council_from_dict(payload) if payload else create_council(world); legion_councils[run_id]=council
 return council

legion_councils: dict[str, LegionCouncil] = {}
@app.post("/api/geopolitics/{run_id}/legion/evaluate")
def legion_evaluate(run_id: str):
    world=get_geo_world(run_id)
    if not world: raise HTTPException(404,"Geopolitical world not found")
    council=get_legion_council(run_id,world)
    evaluate_council(world,council); save_council(run_id,council)
    return {"world_turn":world.turn,"council":council.to_dict()}
@app.post("/api/geopolitics/{run_id}/legion/execute")
def legion_execute(run_id: str):
    world=get_geo_world(run_id)
    if not world: raise HTTPException(404,"Geopolitical world not found")
    council=get_legion_council(run_id,world)
    if not council.proposals: raise HTTPException(409,"Evaluate the LEGION council before execution")
    try: execute_council(world,council)
    except ValueError as exc: raise HTTPException(409,str(exc)) from exc
    save_world(world); save_council(run_id,council)
    save_world(world); save_council(run_id,council)
    save_world(world); save_council(run_id,council)
    return {"world":world.to_dict(),"council":council.to_dict()}
@app.get("/api/geopolitics/{run_id}/legion")
def legion_status(run_id: str):
    world=get_geo_world(run_id)
    if not world: raise HTTPException(404,"Geopolitical world not found")
    council=get_legion_council(run_id,world)
    return {"world_turn":world.turn,"council":council.to_dict()}

@app.get("/api/chronicle/runs")
def chronicle_list_runs(): return chronicle_runs()
@app.get("/api/chronicle/{run_id}/snapshots")
def chronicle_snapshots(run_id: str):
 if get_world_payload(run_id) is None: raise HTTPException(404,"Chronicle run not found")
 return list_snapshots(run_id)
@app.get("/api/chronicle/{run_id}/events")
def chronicle_events(run_id: str,after_sequence: int=-1,limit: int=200):
 if get_world_payload(run_id) is None: raise HTTPException(404,"Chronicle run not found")
 return list_events(run_id,after_sequence,max(1,min(limit,500)))
@app.get("/api/chronicle/{run_id}/replay/{turn}")
def chronicle_replay(run_id: str,turn: int):
 payload=get_snapshot_payload(run_id,turn)
 if payload is None: raise HTTPException(404,"No snapshot exists for this turn")
 return payload
@app.get("/api/chronicle/{run_id}/export")
def chronicle_export(run_id: str):
 payload=get_world_payload(run_id)
 if payload is None: raise HTTPException(404,"Chronicle run not found")
 return {"format":"ares-chronicle-v1","world":payload,"snapshots":list_snapshots(run_id),"events":list_events(run_id,limit=500)}
@app.websocket("/api/chronicle/{run_id}/stream")
async def chronicle_stream(websocket: WebSocket,run_id: str):
 await websocket.accept()
 if get_world_payload(run_id) is None: await websocket.close(code=4404); return
 last_turn=-1
 try:
  while True:
   payload=get_world_payload(run_id)
   if payload is None: break
   if payload["turn"]!=last_turn:
    await websocket.send_json({"type":"world_snapshot","world":payload}); last_turn=payload["turn"]
   await asyncio.sleep(1.0)
 except WebSocketDisconnect: return
