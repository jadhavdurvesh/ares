from ares_sim.warfare import POLICIES, advance_strategy, create_strategy, set_policy

def test_strategy_seed_reproducibility():
    a, b = create_strategy(91), create_strategy(91)
    assert [f.name for f in a.factions] == [f.name for f in b.factions]
    assert [f.economy for f in a.factions] == [f.economy for f in b.factions]

def test_strategy_turn_tracks_all_major_factors():
    state = create_strategy(12)
    advance_strategy(state)
    assert state.turn == 1
    assert len(state.history) == 2
    for faction in state.factions:
        for key in ("legitimacy", "cohesion", "economy", "industry", "logistics",
                    "diplomacy", "information", "technology", "civil_protection",
                    "morale", "resources", "influence"):
            assert 0 <= getattr(faction, key) <= 100

def test_policy_change_is_validated_and_recorded():
    state = create_strategy()
    set_policy(state, "power-1", "civil_protection")
    assert state.factions[0].policy == "civil_protection"
    assert state.events[-1].category == "policy"

def test_unknown_policy_is_rejected():
    state = create_strategy()
    try:
        set_policy(state, "power-1", "real_world_tactics")
    except ValueError:
        pass
    else:
        raise AssertionError("unknown policy should be rejected")
    assert set(POLICIES) >= {"balanced", "diplomacy", "resilience", "civil_protection"}
