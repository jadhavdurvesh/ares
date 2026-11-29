"""LEGION: explainable, bounded policy-agent council for fictional ARES worlds.

This first implementation is deterministic and model-provider-neutral. It establishes
agent contracts, memory, proposal validation and explicit execution boundaries before
any optional NVIDIA or other LLM provider is connected.
"""
from __future__ import annotations
from dataclasses import asdict, dataclass, field
import random
from ares_sim.geopolitics import World, Nation, POLICIES, set_policy

@dataclass
class AgentMemory:
    turn: int
    observation: str
    chosen_policy: str
    outcome_score: float | None = None

@dataclass
class NationAgent:
    nation_id: str
    name: str
    personality: str
    priorities: dict[str, float]
    risk_tolerance: float
    memory: list[AgentMemory] = field(default_factory=list)
    last_proposal: dict | None = None

@dataclass
class AgentProposal:
    agent_id: str
    nation_id: str
    nation_name: str
    policy: str
    confidence: float
    rationale: str
    evidence: dict[str, float]
    status: str = "proposed"
    validation_notes: list[str] = field(default_factory=list)

@dataclass
class LegionCouncil:
    run_id: str
    agents: list[NationAgent]
    proposals: list[AgentProposal] = field(default_factory=list)
    decisions: list[dict] = field(default_factory=list)
    def to_dict(self):
        return asdict(self)

PERSONALITIES = ("consensus_builder", "economic_pragmatist", "social_reformer", "humanitarian", "institutionalist")
def create_council(world: World) -> LegionCouncil:
    agents=[]
    for i,n in enumerate(world.nations):
        rng=random.Random(world.seed*97+i*7919)
        priorities={k:round(rng.uniform(.65,1.35),3) for k in ("economy","humanitarian","governance","diplomacy","cohesion")}
        agents.append(NationAgent(n.id,f"{n.name} Policy Agent",PERSONALITIES[i%len(PERSONALITIES)],priorities,round(rng.uniform(.2,.8),2)))
    return LegionCouncil(world.run_id,agents)

def _scores(n: Nation, a: NationAgent) -> dict[str,float]:
    p=a.priorities
    return {
      "cooperate": n.diplomatic_trust*.35*p["diplomacy"]+n.social_cohesion*.25*p["cohesion"]+n.government_stability*.12,
      "protect_economy": (100-n.economic_health)*.55*p["economy"]+(100-n.energy_security)*.25*p["economy"]+n.infrastructure_resilience*.08,
      "humanitarian": (100-n.food_security)*.45*p["humanitarian"]+(100-n.humanitarian_capacity)*.55*p["humanitarian"]+(100-n.displaced_population_index)*.04,
      "reform": (100-n.government_stability)*.45*p["governance"]+(100-n.public_support)*.55*p["governance"]+(100-n.social_cohesion)*.12*p["cohesion"],
      "assertive_diplomacy": (100-n.diplomatic_trust)*.35*p["diplomacy"]+n.government_stability*.1*(1-a.risk_tolerance),
    }

def evaluate_council(world: World, council: LegionCouncil) -> LegionCouncil:
    proposals=[]
    for a in council.agents:
        n=next((x for x in world.nations if x.id==a.nation_id),None)
        if n is None: continue
        scores=_scores(n,a); ranked=sorted(scores.items(),key=lambda x:x[1],reverse=True)
        policy,top=ranked[0]; second=ranked[1][1]
        confidence=round(min(.99,max(.51,.55+(top-second)/max(1,abs(top))*.35)),2)
        evidence={"public_support":n.public_support,"economic_health":n.economic_health,"food_security":n.food_security,"energy_security":n.energy_security,"government_stability":n.government_stability,"diplomatic_trust":n.diplomatic_trust,"humanitarian_capacity":n.humanitarian_capacity}
        drivers=sorted(evidence.items(),key=lambda x:x[1])
        low=", ".join(f"{k.replace('_',' ')} ({v:.0f})" for k,v in drivers[:2])
        rationale=f"{a.personality.replace('_',' ')} prioritizes {policy.replace('_',' ')}. Lowest observed indicators: {low}. Weighted policy score {top:.1f}; next-best {second:.1f}."
        proposal=AgentProposal(a.nation_id,n.id,n.name,policy,confidence,rationale,evidence)
        notes=[]
        if policy not in POLICIES: notes.append("Policy is not in the supported action set.")
        if not 0<=confidence<=1: notes.append("Confidence is outside the permitted range.")
        if a.last_proposal and a.last_proposal.get("turn")==world.turn: notes.append("Agent already proposed for this turn.")
        proposal.validation_notes=notes
        proposal.status="rejected" if notes else "approved"
        a.last_proposal={"turn":world.turn,"policy":policy,"confidence":confidence,"rationale":rationale}
        a.memory.append(AgentMemory(world.turn,f"Support {n.public_support:.1f}; economy {n.economic_health:.1f}; food {n.food_security:.1f}.",policy))
        a.memory=a.memory[-12:]
        proposals.append(proposal)
    council.proposals=proposals
    return council

def execute_council(world: World, council: LegionCouncil) -> LegionCouncil:
    if council.run_id != world.run_id: raise ValueError("Council and world identifiers do not match")
    if not council.proposals: raise ValueError("Evaluate agents before executing proposals")
    executed=[]
    for p in council.proposals:
        if p.status!="approved": continue
        a=next(x for x in council.agents if x.nation_id==p.nation_id)
        if a.last_proposal is None or a.last_proposal.get("turn")!=world.turn: continue
        set_policy(world,p.nation_id,p.policy)
        p.status="executed"
        executed.append({"turn":world.turn,"agent_id":p.agent_id,"nation_id":p.nation_id,"policy":p.policy,"confidence":p.confidence,"rationale":p.rationale})
    council.decisions.extend(executed)
    council.decisions=council.decisions[-100:]
    return council

def council_from_dict(d):
 return LegionCouncil(run_id=d["run_id"],agents=[NationAgent(nation_id=a["nation_id"],name=a["name"],personality=a["personality"],priorities=a["priorities"],risk_tolerance=a["risk_tolerance"],memory=[AgentMemory(**m) for m in a.get("memory",[])],last_proposal=a.get("last_proposal")) for a in d["agents"]],proposals=[AgentProposal(**p) for p in d.get("proposals",[])],decisions=d.get("decisions",[]))
