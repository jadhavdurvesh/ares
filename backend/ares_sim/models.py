from __future__ import annotations
from dataclasses import dataclass, field, asdict

@dataclass
class Region:
    id: str
    name: str
    terrain: str
    x: int
    y: int
    prosperity: float
    stability: float
    owner: str | None = None
    resources: dict[str, float] = field(default_factory=dict)

@dataclass
class Faction:
    id: str
    name: str
    color: str
    doctrine: str
    resources: dict[str, float]
    morale: float = 70.0
    influence: float = 10.0
    score: float = 0.0
    policy: str = "balanced"

@dataclass
class SimEvent:
    turn: int
    kind: str
    title: str
    description: str
    faction_id: str | None = None
    region_id: str | None = None

@dataclass
class WorldState:
    run_id: str
    seed: int
    turn: int
    status: str
    regions: list[Region]
    factions: list[Faction]
    events: list[SimEvent] = field(default_factory=list)
    metrics: dict[str, list[float]] = field(default_factory=dict)

    def to_dict(self) -> dict:
        return asdict(self)
