from ares_sim.geopolitics import advance, create_treaty, create_world, form_alliance, impose_sanction, open_peace, recommend_policy, set_policy

def test_world_seed_reproducibility():
    a,b=create_world(7),create_world(7)
    assert [n.economic_health for n in a.nations]==[n.economic_health for n in b.nations]
    assert [(r.trust,r.tension) for r in a.relations]==[(r.trust,r.tension) for r in b.relations]
def test_alliance_improves_trust_and_records_membership():
    s=create_world(); before=s.relations[0].trust
    form_alliance(s,["nation-1","nation-2"],"Northstar Accord")
    assert s.relations[0].trust>before and s.relations[0].alliance_id=="alliance-1"
def test_treaty_and_sanction_are_modeled():
    s=create_world()
    assert create_treaty(s,["nation-1","nation-2"],"Relief Compact","humanitarian").active
    assert impose_sanction(s,"nation-1","nation-2",35).active
def test_peace_mediator_must_be_independent():
    s=create_world()
    assert open_peace(s,["nation-1","nation-2"],"nation-3").status=="open"
    try: open_peace(s,["nation-1","nation-2"],"nation-1")
    except ValueError: pass
    else: raise AssertionError("party cannot mediate its own process")
def test_turn_updates_national_indicators():
    s=create_world(22); advance(s)
    assert s.turn==1 and len(s.history)==2
    for n in s.nations:
        for k in ("government_stability","public_support","economic_health","infrastructure_resilience","food_security","energy_security","social_cohesion","diplomatic_trust","humanitarian_capacity"):
            assert 0<=getattr(n,k)<=100
def test_policy_recommendation_and_change():
    s=create_world(); assert recommend_policy(s.nations[0]) in {"cooperate","protect_economy","humanitarian","reform","assertive_diplomacy"}
    set_policy(s,"nation-1","reform"); assert s.nations[0].policy=="reform"
