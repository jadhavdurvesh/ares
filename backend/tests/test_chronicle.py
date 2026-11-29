from ares_sim.geopolitics import create_world, advance

def test_chronicle_round_trip_and_snapshots(tmp_path):
 import ares_sim.chronicle as c
 from sqlalchemy import create_engine
 from sqlalchemy.orm import sessionmaker
 from sqlalchemy.pool import StaticPool
 old_engine=c.engine
 c.engine=create_engine("sqlite://",connect_args={"check_same_thread":False},poolclass=StaticPool)
 c.SessionLocal=sessionmaker(bind=c.engine,expire_on_commit=False)
 c.init_db()
 try:
  w=create_world(123); c.save_world(w); advance(w); c.save_world(w)
  restored=c.world_from_dict(c.get_world_payload(w.run_id))
  assert restored.to_dict()==w.to_dict()
  assert [x["turn"] for x in c.list_snapshots(w.run_id)]==[0,1]
  assert c.get_snapshot_payload(w.run_id,0)["turn"]==0
  assert len(c.list_events(w.run_id))>=1
 finally:
  c.engine.dispose(); c.engine=old_engine; c.SessionLocal=sessionmaker(bind=old_engine,expire_on_commit=False)
