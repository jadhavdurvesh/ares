package org.ares;
import java.time.Instant;
import java.util.*;
/** Deterministic, explainable policy coordinator for fictional ARES scenarios. */
public final class Coordinator {
 public enum Policy { HUMANITARIAN_SUPPORT, ECONOMIC_STABILIZATION, GOVERNANCE_REFORM, DIPLOMATIC_ENGAGEMENT, RESILIENCE_INVESTMENT, STATUS_QUO }
 public record Signal(String nationId,double stability,double economy,double food,double trust) {
  public Signal { if(nationId==null||nationId.isBlank())throw new IllegalArgumentException("nationId required"); for(double v:new double[]{stability,economy,food,trust})if(!Double.isFinite(v)||v<0||v>100)throw new IllegalArgumentException("metrics must be finite and in [0,100]"); }
 }
 public record Proposal(String proposalId,String nationId,Policy policy,double priority,double confidence,String rationale,Map<String,Double> evidence,int rank) {
  public Proposal { Objects.requireNonNull(proposalId);Objects.requireNonNull(nationId);Objects.requireNonNull(policy);Objects.requireNonNull(rationale);evidence=Map.copyOf(evidence);if(!Double.isFinite(priority)||priority<0||priority>100||!Double.isFinite(confidence)||confidence<0||confidence>1||rank<1)throw new IllegalArgumentException("invalid proposal values"); }
 }
 public record DecisionBatch(String scenarioId,Instant evaluatedAt,List<Proposal> proposals,Map<Policy,Integer> policyCounts,int inputCount) {
  public DecisionBatch { proposals=List.copyOf(proposals);policyCounts=Map.copyOf(policyCounts); }
 }
 private static final Comparator<Proposal> ORDER=Comparator.comparingDouble(Proposal::priority).reversed().thenComparing(Proposal::nationId).thenComparing(p->p.policy().name());
 /** Backwards-compatible API: exactly one selected proposal per nation. */
 public List<Proposal> evaluate(List<Signal> signals){return coordinate("default-scenario",signals).proposals();}
 public DecisionBatch coordinate(String scenarioId,List<Signal> signals){
  if(scenarioId==null||scenarioId.isBlank())throw new IllegalArgumentException("scenarioId required");Objects.requireNonNull(signals);
  Set<String> ids=new HashSet<>();List<Proposal> candidates=new ArrayList<>();
  for(Signal s:signals){Objects.requireNonNull(s);if(!ids.add(s.nationId()))throw new IllegalArgumentException("duplicate nation: "+s.nationId());candidates.addAll(candidates(scenarioId,s));}
  Map<String,Proposal> chosen=new TreeMap<>();candidates.stream().sorted(ORDER).forEach(p->chosen.putIfAbsent(p.nationId(),p));
  List<Proposal> sorted=new ArrayList<>(chosen.values());sorted.sort(ORDER);List<Proposal> ranked=new ArrayList<>();EnumMap<Policy,Integer> counts=new EnumMap<>(Policy.class);
  for(int i=0;i<sorted.size();i++){Proposal p=sorted.get(i);Proposal q=new Proposal(p.proposalId(),p.nationId(),p.policy(),p.priority(),p.confidence(),p.rationale(),p.evidence(),i+1);ranked.add(q);counts.merge(q.policy(),1,Integer::sum);}
  return new DecisionBatch(scenarioId,Instant.now(),ranked,counts,signals.size());
 }
 private List<Proposal> candidates(String scenario,Signal s){
  double fg=100-s.food(),eg=100-s.economy(),sg=100-s.stability(),tg=100-s.trust();List<Proposal> out=new ArrayList<>();
  add(out,scenario,s,Policy.HUMANITARIAN_SUPPORT,fg,35,"Food security is below the scenario threshold",Map.of("food_security",s.food(),"food_gap",fg),1);
  add(out,scenario,s,Policy.ECONOMIC_STABILIZATION,eg,35,"Economic health is below the scenario threshold",Map.of("economic_health",s.economy(),"economic_gap",eg),.95);
  add(out,scenario,s,Policy.GOVERNANCE_REFORM,sg,35,"Governance stability is below the scenario threshold",Map.of("stability",s.stability(),"stability_gap",sg),.90);
  add(out,scenario,s,Policy.DIPLOMATIC_ENGAGEMENT,tg,40,"Diplomatic trust is below the scenario threshold",Map.of("diplomatic_trust",s.trust(),"trust_gap",tg),.85);
  double rg=(fg+eg+sg)/3;add(out,scenario,s,Policy.RESILIENCE_INVESTMENT,rg,20,"Multiple civic indicators show resilience pressure",Map.of("food_gap",fg,"economic_gap",eg,"stability_gap",sg),.70);
  if(out.isEmpty())out.add(make(scenario,s,Policy.STATUS_QUO,20,"All monitored indicators remain within baseline thresholds",Map.of("stability",s.stability(),"economy",s.economy(),"food",s.food(),"trust",s.trust()),.60));
  return out;
 }
 private void add(List<Proposal> out,String scenario,Signal s,Policy p,double gap,double threshold,String why,Map<String,Double> evidence,double weight){if(gap>=threshold)out.add(make(scenario,s,p,Math.min(100,gap*weight),why,evidence,Math.min(.99,.55+gap/100*.4)));}
 private Proposal make(String scenario,Signal s,Policy p,double score,String why,Map<String,Double> evidence,double confidence){return new Proposal(scenario+":"+s.nationId()+":"+p.name().toLowerCase(),s.nationId(),p,score,confidence,why,evidence,1);}
 public static void main(String[] args){Coordinator c=new Coordinator();if(args.length>0&&args[0].equals("--self-test")){var b=c.coordinate("demo",List.of(new Signal("nation-a",70,70,20,60),new Signal("nation-b",80,30,80,50)));if(b.proposals().size()!=2||b.proposals().get(0).policy()!=Policy.HUMANITARIAN_SUPPORT||b.proposals().get(0).rank()!=1)throw new IllegalStateException("LEGION self-test failed");System.out.println("ARES LEGION coordinator self-test passed");return;}System.out.println("ARES LEGION coordinator ready; pass --self-test to verify policy ranking.");}
}