from fastapi import FastAPI, HTTPException
from fastapi.middleware.cors import CORSMiddleware
from pydantic import BaseModel, Field
from ares_sim.engine import advance_turn, create_world
from ares_sim.models import WorldState

app = FastAPI(title="ARES API", description="Fictional strategic simulation sandbox.", version="0.2.0")
app.add_middleware(
    CORSMiddleware,
    allow_origins=["http://localhost:5173", "http://127.0.0.1:5173"],
    allow_credentials=True, allow_methods=["*"], allow_headers=["*"],
)
runs: dict[str, WorldState] = {}

class CreateRunRequest(BaseModel):
    seed: int = Field(default=42, ge=0, le=2**31 - 1)
    region_count: int = Field(default=18, ge=9, le=60)

@app.get("/api/health")
def health():
    return {"status":"operational","system":"ARES","version":"0.2.0"}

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
