from fastapi import FastAPI, HTTPException
from fastapi.middleware.cors import CORSMiddleware
from pydantic import BaseModel, Field
from ares_sim.engine import advance_turn, create_world
from ares_sim.models import WorldState
from ares_sim.warfare import StrategyState, advance_strategy, create_strategy, set_policy

app = FastAPI(title="ARES API", description="Fictional strategic simulation sandbox.", version="0.3.0")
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
