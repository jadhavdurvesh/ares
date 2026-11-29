"""CHRONICLE persistence and deterministic historical snapshots."""
from __future__ import annotations
import json, os
from datetime import datetime, timezone
from sqlalchemy import create_engine, String, Integer, Text, UniqueConstraint, select, func
from sqlalchemy.orm import DeclarativeBase, Mapped, mapped_column, sessionmaker
from ares_sim.geopolitics import World, Nation, Relation, Alliance, Treaty, Sanction, Crisis, PeaceProcess, Event
DATABASE_URL=os.getenv("ARES_DATABASE_URL") or os.getenv("DATABASE_URL") or "sqlite:///./ares_chronicle.db"
engine=create_engine(DATABASE_URL,connect_args={"check_same_thread":False} if DATABASE_URL.startswith("sqlite") else {},pool_pre_ping=True)
SessionLocal=sessionmaker(bind=engine,expire_on_commit=False)
class Base(DeclarativeBase): pass
class StoredRun(Base):
 __tablename__="chronicle_runs"
 run_id:Mapped[str]=mapped_column(String(64),primary_key=True)
 seed:Mapped[int]=mapped_column(Integer,nullable=False)
 turn:Mapped[int]=mapped_column(Integer,nullable=False)
 status:Mapped[str]=mapped_column(String(32),nullable=False)
 state_json:Mapped[str]=mapped_column(Text,nullable=False)
 created_at:Mapped[str]=mapped_column(String(40),nullable=False)
 updated_at:Mapped[str]=mapped_column(String(40),nullable=False)
class Snapshot(Base):
 __tablename__="chronicle_snapshots"
 id:Mapped[int]=mapped_column(Integer,primary_key=True,autoincrement=True)
 run_id:Mapped[str]=mapped_column(String(64),index=True,nullable=False)
 turn:Mapped[int]=mapped_column(Integer,nullable=False)
 state_json:Mapped[str]=mapped_column(Text,nullable=False)
 created_at:Mapped[str]=mapped_column(String(40),nullable=False)
 __table_args__=(UniqueConstraint("run_id","turn",name="uq_chronicle_run_turn"),)
class ChronicleEvent(Base):
 __tablename__="chronicle_events"
 id:Mapped[int]=mapped_column(Integer,primary_key=True,autoincrement=True)
 run_id:Mapped[str]=mapped_column(String(64),index=True,nullable=False)
 sequence:Mapped[int]=mapped_column(Integer,nullable=False)
 turn:Mapped[int]=mapped_column(Integer,nullable=False)
 category:Mapped[str]=mapped_column(String(48),nullable=False)
 title:Mapped[str]=mapped_column(String(200),nullable=False)
 detail:Mapped[str]=mapped_column(Text,nullable=False)
 severity:Mapped[str]=mapped_column(String(24),nullable=False)
 created_at:Mapped[str]=mapped_column(String(40),nullable=False)
 __table_args__=(UniqueConstraint("run_id","sequence",name="uq_chronicle_event_sequence"),)
class StoredCouncil(Base):
 __tablename__="chronicle_councils"
 run_id:Mapped[str]=mapped_column(String(64),primary_key=True)
 council_json:Mapped[str]=mapped_column(Text,nullable=False)
 updated_at:Mapped[str]=mapped_column(String(40),nullable=False)
def init_db(): Base.metadata.create_all(engine)
def now(): return datetime.now(timezone.utc).isoformat()
def save_world(world:World):
 stamp=now(); encoded=json.dumps(world.to_dict(),separators=(",",":"))
 with SessionLocal.begin() as db:
  row=db.get(StoredRun,world.run_id)
  if row is None: db.add(StoredRun(run_id=world.run_id,seed=world.seed,turn=world.turn,status=world.status,state_json=encoded,created_at=stamp,updated_at=stamp))
  else: row.seed=world.seed; row.turn=world.turn; row.status=world.status; row.state_json=encoded; row.updated_at=stamp
  snap=db.scalar(select(Snapshot).where(Snapshot.run_id==world.run_id,Snapshot.turn==world.turn))
  if snap is None: db.add(Snapshot(run_id=world.run_id,turn=world.turn,state_json=encoded,created_at=stamp))
  else: snap.state_json=encoded; snap.created_at=stamp
  existing=db.scalar(select(func.max(ChronicleEvent.sequence)).where(ChronicleEvent.run_id==world.run_id))
  seq=(existing if existing is not None else -1)+1
  for ev in world.events[seq:]:
   db.add(ChronicleEvent(run_id=world.run_id,sequence=seq,turn=ev.turn,category=ev.category,title=ev.title,detail=ev.detail,severity=ev.severity,created_at=stamp)); seq+=1
def world_from_dict(d):
 return World(run_id=d["run_id"],seed=d["seed"],turn=d["turn"],status=d["status"],market_stress=d["market_stress"],climate_pressure=d["climate_pressure"],nations=[Nation(**x) for x in d["nations"]],relations=[Relation(**x) for x in d["relations"]],alliances=[Alliance(**x) for x in d.get("alliances",[])],treaties=[Treaty(**x) for x in d.get("treaties",[])],sanctions=[Sanction(**x) for x in d.get("sanctions",[])],crises=[Crisis(**x) for x in d.get("crises",[])],peace_processes=[PeaceProcess(**x) for x in d.get("peace_processes",[])],events=[Event(**x) for x in d.get("events",[])],history=d.get("history",[]))
def get_world_payload(run_id):
 with SessionLocal() as db:
  row=db.get(StoredRun,run_id); return json.loads(row.state_json) if row else None
def get_snapshot_payload(run_id,turn):
 with SessionLocal() as db:
  row=db.scalar(select(Snapshot).where(Snapshot.run_id==run_id,Snapshot.turn==turn)); return json.loads(row.state_json) if row else None
def list_runs():
 with SessionLocal() as db:
  rows=db.scalars(select(StoredRun).order_by(StoredRun.updated_at.desc())).all()
  return [{"run_id":r.run_id,"seed":r.seed,"turn":r.turn,"status":r.status,"created_at":r.created_at,"updated_at":r.updated_at} for r in rows]
def list_snapshots(run_id):
 with SessionLocal() as db:
  rows=db.scalars(select(Snapshot).where(Snapshot.run_id==run_id).order_by(Snapshot.turn)).all()
  return [{"turn":r.turn,"created_at":r.created_at} for r in rows]
def list_events(run_id,after_sequence=-1,limit=200):
 with SessionLocal() as db:
  rows=db.scalars(select(ChronicleEvent).where(ChronicleEvent.run_id==run_id,ChronicleEvent.sequence>after_sequence).order_by(ChronicleEvent.sequence).limit(limit)).all()
  return [{"sequence":r.sequence,"turn":r.turn,"category":r.category,"title":r.title,"detail":r.detail,"severity":r.severity,"created_at":r.created_at} for r in rows]
def save_council(run_id,council):
 with SessionLocal.begin() as db:
  row=db.get(StoredCouncil,run_id); encoded=json.dumps(council.to_dict())
  if row is None: db.add(StoredCouncil(run_id=run_id,council_json=encoded,updated_at=now()))
  else: row.council_json=encoded; row.updated_at=now()
def get_council_payload(run_id):
 with SessionLocal() as db:
  row=db.get(StoredCouncil,run_id); return json.loads(row.council_json) if row else None
