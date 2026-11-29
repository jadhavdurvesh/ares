from ares_sim.geopolitics import create_world, advance
from ares_sim.legion import create_council, evaluate_council, execute_council

def test_council_creates_one_independent_agent_per_nation():
    world=create_world(17)
    council=create_council(world)
    assert len(council.agents)==len(world.nations)
    assert len({a.nation_id for a in council.agents})==len(world.nations)

def test_agent_evaluation_is_explainable_and_bounded():
    world=create_world(17)
    council=evaluate_council(world,create_council(world))
    assert len(council.proposals)==len(world.nations)
    for p in council.proposals:
        assert p.status=="approved"
        assert 0<=p.confidence<=1
        assert p.rationale and p.evidence

def test_execution_is_explicit_and_changes_only_policy():
    world=create_world(17)
    council=evaluate_council(world,create_council(world))
    before=world.turn
    execute_council(world,council)
    assert world.turn==before
    assert all(p.status=="executed" for p in council.proposals)
    assert len(council.decisions)==len(world.nations)

def test_evaluation_memory_is_bounded():
    world=create_world(1)
    council=create_council(world)
    for i in range(15):
        evaluate_council(world,council)
        advance(world)
    assert all(len(a.memory)<=12 for a in council.agents)

def test_execution_requires_current_evaluation():
    world=create_world(1)
    council=create_council(world)
    try: execute_council(world,council)
    except ValueError: pass
    else: raise AssertionError("execution without evaluation must be rejected")
