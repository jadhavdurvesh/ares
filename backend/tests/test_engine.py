from ares_sim.engine import advance_turn, create_world

def test_seed_reproducibility():
    a, b = create_world(123), create_world(123)
    assert [(r.name,r.prosperity,r.owner) for r in a.regions] == [(r.name,r.prosperity,r.owner) for r in b.regions]

def test_turn_advances_and_records_metrics():
    world = create_world(7)
    advance_turn(world)
    assert world.turn == 1
    assert len(world.metrics["stability"]) == 2
    assert len(world.events) >= 1

def test_initial_world_has_three_factions_and_eighteen_regions():
    world = create_world()
    assert len(world.factions) == 3
    assert len(world.regions) == 18
    assert all(0 <= r.stability <= 100 for r in world.regions)
