"""High-level fictional conflict dynamics.

This module models institutions, resilience, diplomacy, economic pressure,
information quality and humanitarian outcomes. It intentionally excludes
real-world geography, targeting, weapon employment and tactical instructions.
"""
from __future__ import annotations

from dataclasses import asdict, dataclass, field
import random
import uuid

POLICIES = {
    "balanced": "Balance resilience, diplomacy and research.",
    "diplomacy": "Prioritize negotiations and de-escalation.",
    "resilience": "Prioritize infrastructure and supply resilience.",
    "civil_protection": "Prioritize civilian protection and recovery.",
    "innovation": "Prioritize scientific and institutional innovation.",
    "mobilization": "Prioritize industrial output with higher social and economic strain.",
}
NAMES = ["Helios Compact", "Nyx Collective", "Aegis Union", "Thalassa League", "Orion Assembly"]

@dataclass
class StrategicFaction:
    id: str
    name: str
    policy: str
    legitimacy: float
    cohesion: float
    economy: float
    industry: float
    logistics: float
    diplomacy: float
    information: float
    technology: float
    civil_protection: float
    morale: float
    resources: float
    influence: float
    score: float = 0.0

@dataclass
class StrategicEvent:
    turn: int
    category: str
    title: str
    detail: str
    severity: str = "info"

@dataclass
class StrategyState:
    run_id: str
    seed: int
    turn: int
    status: str
    global_climate_stress: float
    global_market_stress: float
    escalation_pressure: float
    humanitarian_risk: float
    factions: list[StrategicFaction]
    events: list[StrategicEvent] = field(default_factory=list)
    history: list[dict[str, float]] = field(default_factory=list)

    def to_dict(self) -> dict:
        return asdict(self)

def _clamp(value: float) -> float:
    return round(max(0.0, min(100.0, value)), 2)

def create_strategy(seed: int = 42, faction_count: int = 3) -> StrategyState:
    if not 2 <= faction_count <= 5:
        raise ValueError("faction_count must be between 2 and 5")
    rng = random.Random(seed ^ 0xA2E5)
    policies = ["balanced", "diplomacy", "resilience", "civil_protection", "innovation"]
    factions = []
    for i in range(faction_count):
        factions.append(StrategicFaction(
            id=f"power-{i+1}",
            name=NAMES[i],
            policy=policies[i],
            legitimacy=_clamp(rng.uniform(58, 84)),
            cohesion=_clamp(rng.uniform(55, 85)),
            economy=_clamp(rng.uniform(55, 88)),
            industry=_clamp(rng.uniform(45, 82)),
            logistics=_clamp(rng.uniform(48, 84)),
            diplomacy=_clamp(rng.uniform(35, 75)),
            information=_clamp(rng.uniform(45, 80)),
            technology=_clamp(rng.uniform(30, 65)),
            civil_protection=_clamp(rng.uniform(40, 75)),
            morale=_clamp(rng.uniform(55, 85)),
            resources=_clamp(rng.uniform(60, 90)),
            influence=_clamp(rng.uniform(20, 50)),
        ))
    state = StrategyState(
        run_id=str(uuid.uuid4()), seed=seed, turn=0, status="active",
        global_climate_stress=_clamp(rng.uniform(10, 38)),
        global_market_stress=_clamp(rng.uniform(12, 32)),
        escalation_pressure=22.0, humanitarian_risk=16.0,
        factions=factions,
    )
    _record(state)
    state.events.append(StrategicEvent(
        turn=0, category="system", title="Strategic environment initialized",
        detail="Fictional geopolitical scenario generated. All indicators are abstract simulation values.",
    ))
    return state

def set_policy(state: StrategyState, faction_id: str, policy: str) -> None:
    if policy not in POLICIES:
        raise ValueError(f"Unknown policy. Choose one of: {', '.join(POLICIES)}")
    faction = next((f for f in state.factions if f.id == faction_id), None)
    if faction is None:
        raise ValueError("Unknown faction identifier")
    faction.policy = policy
    state.events.append(StrategicEvent(
        turn=state.turn, category="policy", title="Policy revised",
        detail=f"{faction.name} adopted the {policy.replace('_', ' ')} policy.",
    ))

def _record(state: StrategyState) -> None:
    fs = state.factions
    def mean(key: str) -> float:
        return round(sum(getattr(f, key) for f in fs) / len(fs), 2)
    state.history.append({
        "turn": float(state.turn),
        "legitimacy": mean("legitimacy"),
        "economic_health": mean("economy"),
        "logistics_resilience": mean("logistics"),
        "social_cohesion": mean("cohesion"),
        "diplomatic_capacity": mean("diplomacy"),
        "information_quality": mean("information"),
        "civilian_protection": mean("civil_protection"),
        "technology": mean("technology"),
        "escalation_pressure": state.escalation_pressure,
        "humanitarian_risk": state.humanitarian_risk,
    })

def advance_strategy(state: StrategyState) -> StrategyState:
    if state.status != "active":
        return state
    rng = random.Random(state.seed + 104729 * (state.turn + 1))
    state.turn += 1
    state.global_climate_stress = _clamp(state.global_climate_stress + rng.uniform(-2.5, 3.2))
    state.global_market_stress = _clamp(state.global_market_stress + rng.uniform(-2.0, 3.0))
    diplomatic_mean = sum(f.diplomacy for f in state.factions) / len(state.factions)
    cohesion_mean = sum(f.cohesion for f in state.factions) / len(state.factions)
    info_mean = sum(f.information for f in state.factions) / len(state.factions)
    resource_gap = sum(max(0, 65 - f.resources) for f in state.factions) / len(state.factions)
    escalation_delta = (
        (48 - diplomatic_mean) * 0.045
        + (55 - cohesion_mean) * 0.018
        + (55 - info_mean) * 0.014
        + resource_gap * 0.025
        + state.global_market_stress * 0.012
        - 1.7
    )
    state.escalation_pressure = _clamp(state.escalation_pressure + escalation_delta)
    event_pool = []
    for f in state.factions:
        policy = f.policy
        # Baseline drift: climate and market shocks affect all institutions.
        f.economy = _clamp(f.economy - state.global_market_stress * .018 - state.global_climate_stress * .012 + rng.uniform(-1.0, 1.1))
        f.logistics = _clamp(f.logistics - state.global_climate_stress * .012 + rng.uniform(-.8, .9))
        f.cohesion = _clamp(f.cohesion - state.escalation_pressure * .012 + rng.uniform(-.8, .8))
        f.information = _clamp(f.information + rng.uniform(-1.2, 1.0))
        f.diplomacy = _clamp(f.diplomacy + rng.uniform(-.5, .7))
        f.legitimacy = _clamp(f.legitimacy + (f.civil_protection - 55) * .018 + (f.cohesion - 60) * .012 + rng.uniform(-.7, .6))
        f.technology = _clamp(f.technology + .18 + (f.economy - 50) * .004)
        f.resources = _clamp(f.resources + (f.economy - 50) * .035 - state.global_market_stress * .018 + rng.uniform(-.8, .8))
        f.morale = _clamp(f.morale + (f.cohesion - 60) * .025 + (f.legitimacy - 60) * .02 - state.escalation_pressure * .012 + rng.uniform(-.8, .8))
        if policy == "diplomacy":
            f.diplomacy = _clamp(f.diplomacy + 2.2)
            f.influence = _clamp(f.influence + 1.2)
            f.cohesion = _clamp(f.cohesion + .25)
        elif policy == "resilience":
            f.logistics = _clamp(f.logistics + 1.8)
            f.industry = _clamp(f.industry + .6)
            f.resources = _clamp(f.resources - .6)
        elif policy == "civil_protection":
            f.civil_protection = _clamp(f.civil_protection + 2.0)
            f.legitimacy = _clamp(f.legitimacy + .7)
            f.resources = _clamp(f.resources - .7)
        elif policy == "innovation":
            f.technology = _clamp(f.technology + 1.5)
            f.information = _clamp(f.information + .7)
            f.economy = _clamp(f.economy - .3)
        elif policy == "mobilization":
            f.industry = _clamp(f.industry + 1.8)
            f.resources = _clamp(f.resources - 1.5)
            f.cohesion = _clamp(f.cohesion - .8)
            f.economy = _clamp(f.economy - .7)
        else:
            f.diplomacy = _clamp(f.diplomacy + .5)
            f.logistics = _clamp(f.logistics + .5)
            f.civil_protection = _clamp(f.civil_protection + .35)
        f.score = round(
            f.legitimacy * .12 + f.cohesion * .12 + f.economy * .14
            + f.industry * .10 + f.logistics * .12 + f.diplomacy * .10
            + f.information * .08 + f.technology * .08
            + f.civil_protection * .08 + f.morale * .06, 2
        )
        if f.economy < 35:
            event_pool.append(StrategicEvent(state.turn, "economy", "Economic contraction", f"{f.name} entered a period of elevated economic stress.", "warning"))
        if f.legitimacy < 30:
            event_pool.append(StrategicEvent(state.turn, "governance", "Legitimacy crisis", f"{f.name} faces a severe fictional governance and public-trust challenge.", "critical"))
    protection = sum(f.civil_protection for f in state.factions) / len(state.factions)
    cohesion = sum(f.cohesion for f in state.factions) / len(state.factions)
    state.humanitarian_risk = _clamp(
        state.humanitarian_risk + state.escalation_pressure * .035
        + state.global_climate_stress * .018 + state.global_market_stress * .012
        - protection * .045 - cohesion * .012 + 1.2
    )
    if diplomatic_mean > 68 and state.escalation_pressure < 35:
        event_pool.append(StrategicEvent(state.turn, "diplomacy", "Confidence-building agreement", "Factions established a fictional confidence-building framework.", "positive"))
    if state.humanitarian_risk > 65:
        event_pool.append(StrategicEvent(state.turn, "humanitarian", "Civilian vulnerability elevated", "Humanitarian risk indicators exceed the scenario's alert threshold.", "critical"))
    if not event_pool:
        event_pool.append(StrategicEvent(state.turn, "system", "Strategic review completed", "Economic, institutional, diplomatic and humanitarian indicators recalculated."))
    state.events.extend(event_pool[:8])
    state.events = state.events[-120:]
    if state.turn >= 200:
        state.status = "completed"
    _record(state)
    return state
