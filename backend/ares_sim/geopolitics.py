"""OLYMPUS fictional geopolitical systems simulation."""
from __future__ import annotations
from dataclasses import asdict, dataclass, field
import random, uuid

POLICIES=("cooperate","protect_economy","humanitarian","reform","assertive_diplomacy")
NAMES=("Helios Compact","Nyx Collective","Aegis Union","Thalassa League","Orion Assembly")
@dataclass
class Nation:
    id:str; name:str; government_stability:float; public_support:float
    economic_health:float; infrastructure_resilience:float; food_security:float
    energy_security:float; social_cohesion:float; diplomatic_trust:float
    humanitarian_capacity:float; policy:str="cooperate"; domestic_pressure:float=0
    displaced_population_index:float=0; score:float=0
@dataclass
class Relation:
    a:str; b:str; trust:float; trade_dependency:float; tension:float; alliance_id:str|None=None
@dataclass
class Alliance:
    id:str; name:str; members:list[str]; cohesion:float; created_turn:int
@dataclass
class Treaty:
    id:str; name:str; parties:list[str]; kind:str; compliance:float; created_turn:int; active:bool=True
@dataclass
class Sanction:
    id:str; issuer:str; target:str; intensity:float; created_turn:int; active:bool=True
@dataclass
class Crisis:
    id:str; nation_id:str; kind:str; severity:float; created_turn:int; resolved:bool=False
@dataclass
class PeaceProcess:
    id:str; parties:list[str]; mediator:str; progress:float; status:str; created_turn:int
@dataclass
class Event:
    turn:int; category:str; title:str; detail:str; severity:str="info"
@dataclass
class World:
    run_id:str; seed:int; turn:int; status:str; market_stress:float; climate_pressure:float
    nations:list[Nation]; relations:list[Relation]
    alliances:list[Alliance]=field(default_factory=list)
    treaties:list[Treaty]=field(default_factory=list)
    sanctions:list[Sanction]=field(default_factory=list)
    crises:list[Crisis]=field(default_factory=list)
    peace_processes:list[PeaceProcess]=field(default_factory=list)
    events:list[Event]=field(default_factory=list)
    history:list[dict[str,float]]=field(default_factory=list)
    def to_dict(self): return asdict(self)

def clamp(x): return round(max(0,min(100,x)),2)
def nation(s,nid):
    n=next((x for x in s.nations if x.id==nid),None)
    if n is None: raise ValueError("Unknown nation identifier")
    return n
def relation(s,a,b):
    r=next((x for x in s.relations if {x.a,x.b}=={a,b}),None)
    if r is None: raise ValueError("No bilateral relationship exists")
    return r
def create_world(seed=42,nation_count=5):
    if not 3<=nation_count<=5: raise ValueError("nation_count must be 3..5")
    rng=random.Random(seed^0x04A2E5)
    ns=[]
    for i in range(nation_count):
        vals=[rng.uniform(lo,hi) for lo,hi in [(58,88),(48,82),(55,90),(45,85),(55,92),(45,88),(52,86),(35,75),(40,82)]]
        ns.append(Nation(f"nation-{i+1}",NAMES[i],*map(clamp,vals)))
    rs=[Relation(ns[i].id,ns[j].id,clamp(rng.uniform(25,82)),clamp(rng.uniform(12,75)),clamp(rng.uniform(8,48))) for i in range(nation_count) for j in range(i+1,nation_count)]
    s=World(str(uuid.uuid4()),seed,0,"active",clamp(rng.uniform(12,32)),clamp(rng.uniform(10,35)),ns,rs)
    s.events.append(Event(0,"system","Geopolitical world initialized","Fictional nations, relationships and economic dependencies generated."))
    record(s); return s
def form_alliance(s,members,name):
    ms=list(dict.fromkeys(members))
    if len(ms)<2: raise ValueError("Alliance requires two or more nations")
    for x in ms: nation(s,x)
    a=Alliance(f"alliance-{len(s.alliances)+1}",name[:64],ms,65,s.turn); s.alliances.append(a)
    for i,x in enumerate(ms):
        for y in ms[i+1:]:
            r=relation(s,x,y); r.alliance_id=a.id; r.trust=clamp(r.trust+12); r.tension=clamp(r.tension-8)
    s.events.append(Event(s.turn,"diplomacy","Alliance established",f"{name} established by {len(ms)} fictional nations.","positive")); return a
def create_treaty(s,parties,name,kind):
    ps=list(dict.fromkeys(parties))
    if len(ps)<2: raise ValueError("Treaty requires two or more parties")
    if kind not in {"trade","humanitarian","climate","non_aggression","reconstruction"}: raise ValueError("Unsupported treaty category")
    for x in ps: nation(s,x)
    t=Treaty(f"treaty-{len(s.treaties)+1}",name[:64],ps,kind,75,s.turn); s.treaties.append(t)
    s.events.append(Event(s.turn,"treaty","Treaty signed",f"{name}: {kind.replace('_',' ')} framework entered into force.","positive")); return t
def impose_sanction(s,issuer,target,intensity):
    if issuer==target or not 0<=intensity<=100: raise ValueError("Invalid sanction parties or intensity")
    nation(s,issuer); nation(s,target)
    x=Sanction(f"sanction-{len(s.sanctions)+1}",issuer,target,intensity,s.turn); s.sanctions.append(x)
    r=relation(s,issuer,target); r.tension=clamp(r.tension+intensity*.18); r.trust=clamp(r.trust-intensity*.12)
    s.events.append(Event(s.turn,"economy","Economic restriction announced",f"{issuer} introduced an abstract restriction affecting {target}.","warning")); return x
def open_peace(s,parties,mediator):
    ps=list(dict.fromkeys(parties))
    if len(ps)<2: raise ValueError("Peace process requires two or more parties")
    for x in ps: nation(s,x)
    nation(s,mediator)
    if mediator in ps: raise ValueError("Mediator cannot be a negotiating party")
    p=PeaceProcess(f"peace-{len(s.peace_processes)+1}",ps,mediator,5,"open",s.turn); s.peace_processes.append(p)
    s.events.append(Event(s.turn,"diplomacy","Peace process opened",f"{mediator} is facilitating fictional dialogue.","positive")); return p
def set_policy(s,nid,policy):
    if policy not in POLICIES: raise ValueError("Unsupported national policy")
    n=nation(s,nid); n.policy=policy
    s.events.append(Event(s.turn,"policy","National policy changed",f"{n.name} adopted {policy.replace('_',' ')}."))
def recommend_policy(n):
    scores={"cooperate":n.diplomatic_trust*.35+n.social_cohesion*.25,
    "protect_economy":(100-n.economic_health)*.55+(100-n.energy_security)*.25,
    "humanitarian":(100-n.food_security)*.45+(100-n.humanitarian_capacity)*.55,
    "reform":(100-n.government_stability)*.45+(100-n.public_support)*.55,
    "assertive_diplomacy":(100-n.diplomatic_trust)*.35+n.government_stability*.1}
    return max(scores,key=scores.get)
def record(s):
    ns=s.nations
    def avg(k): return round(sum(getattr(n,k) for n in ns)/len(ns),2)
    s.history.append({"turn":float(s.turn),"government_stability":avg("government_stability"),"public_support":avg("public_support"),"economic_health":avg("economic_health"),"infrastructure_resilience":avg("infrastructure_resilience"),"food_security":avg("food_security"),"energy_security":avg("energy_security"),"social_cohesion":avg("social_cohesion"),"diplomatic_trust":avg("diplomatic_trust"),"humanitarian_capacity":avg("humanitarian_capacity"),"market_stress":s.market_stress,"climate_pressure":s.climate_pressure,"displacement_index":round(avg("displaced_population_index"),2),"relationship_tension":round(sum(r.tension for r in s.relations)/len(s.relations),2)})
def advance(s):
    if s.status!="active": return s
    rng=random.Random(s.seed+65537*(s.turn+1)); s.turn+=1
    s.market_stress=clamp(s.market_stress+rng.uniform(-2,2.8)); s.climate_pressure=clamp(s.climate_pressure+rng.uniform(-1.2,2.1))
    events=[]
    for r in s.relations:
        a,b=nation(s,r.a),nation(s,r.b)
        r.tension=clamp(r.tension+(50-r.trust)*.018+(s.market_stress-35)*.008+rng.uniform(-1,.8))
        r.trust=clamp(r.trust+(a.diplomatic_trust+b.diplomatic_trust-100)*.008-r.tension*.009+rng.uniform(-.6,.7))
        if r.alliance_id:
            al=next((x for x in s.alliances if x.id==r.alliance_id),None)
            if al: al.cohesion=clamp(al.cohesion+(r.trust-50)*.012-r.tension*.01)
    for t in s.treaties:
        if not t.active: continue
        ms=[nation(s,x) for x in t.parties]
        t.compliance=clamp(t.compliance+(sum(n.diplomatic_trust for n in ms)/len(ms)-50)*.025+rng.uniform(-.7,.5))
        benefit=t.compliance/100*.22
        for n in ms:
            key={"trade":"economic_health","humanitarian":"humanitarian_capacity","climate":"infrastructure_resilience","non_aggression":"government_stability","reconstruction":"infrastructure_resilience"}[t.kind]
            setattr(n,key,clamp(getattr(n,key)+benefit*(1.5 if t.kind in {"humanitarian","reconstruction"} else 1)))
    for x in s.sanctions:
        if not x.active: continue
        issuer,target=nation(s,x.issuer),nation(s,x.target); exposure=relation(s,x.issuer,x.target).trade_dependency/100; pressure=x.intensity/100
        target.economic_health=clamp(target.economic_health-pressure*exposure*1.25)
        target.energy_security=clamp(target.energy_security-pressure*exposure*.45)
        issuer.economic_health=clamp(issuer.economic_health-pressure*exposure*.38)
        issuer.public_support=clamp(issuer.public_support-pressure*.12)
    for n in s.nations:
        n.food_security=clamp(n.food_security-s.climate_pressure*.009-s.market_stress*.008+rng.uniform(-.7,.6))
        n.energy_security=clamp(n.energy_security-s.market_stress*.006+rng.uniform(-.6,.6))
        n.economic_health=clamp(n.economic_health-s.market_stress*.014-s.climate_pressure*.006+rng.uniform(-.8,.7))
        n.infrastructure_resilience=clamp(n.infrastructure_resilience-s.climate_pressure*.008+rng.uniform(-.5,.6))
        n.social_cohesion=clamp(n.social_cohesion-max(0,50-n.public_support)*.012+rng.uniform(-.6,.5))
        n.government_stability=clamp(n.government_stability+(n.public_support-55)*.018+(n.social_cohesion-55)*.012+rng.uniform(-.7,.6))
        n.public_support=clamp(n.public_support+(n.food_security-55)*.025+(n.economic_health-55)*.018-s.market_stress*.012+rng.uniform(-.8,.7))
        n.humanitarian_capacity=clamp(n.humanitarian_capacity+(n.infrastructure_resilience-55)*.012+rng.uniform(-.4,.5))
        if n.policy=="cooperate": n.diplomatic_trust=clamp(n.diplomatic_trust+1.2); n.social_cohesion=clamp(n.social_cohesion+.25)
        elif n.policy=="protect_economy": n.economic_health=clamp(n.economic_health+.7); n.energy_security=clamp(n.energy_security+.5); n.diplomatic_trust=clamp(n.diplomatic_trust-.2)
        elif n.policy=="humanitarian": n.humanitarian_capacity=clamp(n.humanitarian_capacity+1.8); n.public_support=clamp(n.public_support+.5); n.economic_health=clamp(n.economic_health-.25)
        elif n.policy=="reform": n.government_stability=clamp(n.government_stability+.6); n.social_cohesion=clamp(n.social_cohesion+1); n.public_support=clamp(n.public_support+.8)
        else: n.diplomatic_trust=clamp(n.diplomatic_trust-.25); n.government_stability=clamp(n.government_stability+.35)
        n.domestic_pressure=clamp((100-n.public_support)*.45+(100-n.food_security)*.25+(100-n.economic_health)*.3)
        n.displaced_population_index=clamp(n.displaced_population_index+max(0,48-n.food_security)*.025+max(0,40-n.humanitarian_capacity)*.018-n.humanitarian_capacity*.004)
        if n.public_support<32 and not any(c.nation_id==n.id and not c.resolved for c in s.crises):
            s.crises.append(Crisis(f"crisis-{len(s.crises)+1}",n.id,"public_trust",clamp(55-n.public_support),s.turn))
            events.append(Event(s.turn,"governance","Public confidence crisis",f"{n.name} entered a fictional public-confidence crisis.","warning"))
        if n.food_security<28: events.append(Event(s.turn,"humanitarian","Food security emergency",f"{n.name} crossed the food-security alert threshold.","critical"))
        if n.infrastructure_resilience<25: events.append(Event(s.turn,"infrastructure","Infrastructure resilience alert",f"{n.name} faces elevated infrastructure fragility.","warning"))
        n.score=round(sum(getattr(n,k) for k in ("government_stability","public_support","economic_health","infrastructure_resilience","food_security","energy_security","social_cohesion","diplomatic_trust","humanitarian_capacity"))/9,2)
    for p in s.peace_processes:
        if p.status!="open": continue
        rs=[relation(s,a,b) for i,a in enumerate(p.parties) for b in p.parties[i+1:]]
        trust=sum(r.trust for r in rs)/max(1,len(rs)); tension=sum(r.tension for r in rs)/max(1,len(rs))
        p.progress=clamp(p.progress+(trust-tension)*.035+rng.uniform(-1.2,1.4))
        if p.progress>=100:
            p.status="agreement_reached"
            for r in rs: r.tension=clamp(r.tension-12); r.trust=clamp(r.trust+8)
            events.append(Event(s.turn,"diplomacy","Peace framework reached","Negotiators completed a fictional agreement framework.","positive"))
    if not events: events.append(Event(s.turn,"system","World systems recalculated","Economic, political, diplomatic and humanitarian systems completed their cycle."))
    s.events.extend(events[:12]); s.events=s.events[-200:]; record(s)
    if s.turn>=300: s.status="completed"
    return s
