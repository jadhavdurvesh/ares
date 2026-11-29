from __future__ import annotations
import random
import uuid
from .models import Faction, Region, SimEvent, WorldState

TERRAINS = ["highlands", "forest", "plains", "coast", "mesa"]
FACTION_SEEDS = [
    ("Helios Compact", "#d8a34a", "adaptive"),
    ("Nyx Collective", "#9b7ae5", "resilient"),
    ("Aegis Union", "#4aa7c8", "cooperative"),
]

def create_world(seed: int = 42, region_count: int = 18) -> WorldState:
    rng = random.Random(seed)
    factions = [
        Faction(
            id=f"faction-{i+1}", name=name, color=color, doctrine=doctrine,
            resources={
                "energy": rng.randint(65, 100),
                "materials": rng.randint(55, 95),
                "provisions": rng.randint(65, 105),
                "research": rng.randint(10, 30),
            },
            morale=rng.randint(62, 88), influence=rng.randint(8, 18),
            policy=["balanced", "innovation", "stability"][i],
        )
        for i, (name, color, doctrine) in enumerate(FACTION_SEEDS)
    ]
    regions = []
    for i in range(region_count):
        owner = factions[i % 3].id if i < 6 else None
        regions.append(Region(
            id=f"region-{i+1:02d}",
            name=f"{rng.choice(['Aster','Thessa','Kyr','Orion','Eryx','Myr'])}-{i+1:02d}",
            terrain=TERRAINS[i % len(TERRAINS)], x=i % 6, y=i // 6,
            prosperity=round(rng.uniform(35, 90), 1),
            stability=round(rng.uniform(45, 95), 1),
            owner=owner,
            resources={k: round(rng.uniform(1, 8), 1) for k in ("energy","materials","provisions")},
        ))
    world = WorldState(
        run_id=str(uuid.uuid4()), seed=seed, turn=0, status="active",
        regions=regions, factions=factions,
        metrics={"prosperity": [], "stability": [], "research": []},
    )
    _record_metrics(world)
    return world

def _record_metrics(world: WorldState) -> None:
    owned = [r for r in world.regions if r.owner]
    world.metrics["prosperity"].append(round(sum(r.prosperity for r in owned) / max(1, len(owned)), 2))
    world.metrics["stability"].append(round(sum(r.stability for r in world.regions) / max(1, len(world.regions)), 2))
    world.metrics["research"].append(round(sum(f.resources["research"] for f in world.factions), 2))

def advance_turn(world: WorldState) -> WorldState:
    if world.status != "active":
        return world
    rng = random.Random(world.seed + world.turn * 7919)
    world.turn += 1
    for faction in world.factions:
        owned = [r for r in world.regions if r.owner == faction.id]
        if not owned:
            faction.morale = max(0, faction.morale - 1.5)
            continue
        production = sum(r.prosperity for r in owned) / 100
        faction.resources["energy"] = min(200, faction.resources["energy"] + production * 1.3)
        faction.resources["materials"] = min(200, faction.resources["materials"] + production * 0.8)
        faction.resources["provisions"] = min(200, faction.resources["provisions"] + production)
        faction.resources["research"] = min(200, faction.resources["research"] + len(owned) * 0.65)
        for region in owned:
            if faction.policy == "innovation":
                region.prosperity = min(100, region.prosperity + rng.uniform(.2, 1.2))
                region.stability = max(0, region.stability - rng.uniform(0, .4))
            elif faction.policy == "stability":
                region.stability = min(100, region.stability + rng.uniform(.3, 1))
                region.prosperity = min(100, region.prosperity + rng.uniform(0, .5))
            else:
                region.prosperity = min(100, region.prosperity + rng.uniform(.1, .7))
                region.stability = min(100, region.stability + rng.uniform(0, .5))
        faction.morale = min(100, max(0, faction.morale + rng.uniform(-1, 1.5)))
        faction.score = round(
            sum(r.prosperity + r.stability for r in owned) / 2
            + faction.resources["research"] * .4 + faction.morale, 2
        )
        if rng.random() < .12:
            candidate = next((r for r in world.regions if r.owner is None), None)
            if candidate and faction.influence >= 10:
                candidate.owner = faction.id
                faction.influence = max(0, faction.influence - 2)
                world.events.append(SimEvent(
                    turn=world.turn, kind="diplomacy", title="Regional accord",
                    description=f"{candidate.name} joined {faction.name} through negotiation.",
                    faction_id=faction.id, region_id=candidate.id,
                ))
    if not any(e.turn == world.turn for e in world.events):
        world.events.append(SimEvent(
            turn=world.turn, kind="system", title="Simulation cycle completed",
            description=f"Turn {world.turn} completed. Indicators recalculated.",
        ))
    _record_metrics(world)
    return world
