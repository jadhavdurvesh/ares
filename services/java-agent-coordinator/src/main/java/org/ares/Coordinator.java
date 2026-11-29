package org.ares;

import java.util.ArrayList;
import java.util.Comparator;
import java.util.List;
import java.util.Map;

/** Deterministic, side-effect-free proposal ranking boundary for LEGION. */
public final class Coordinator {
    public record Signal(String nationId, double stability, double economy, double food, double trust) {
        public Signal {
            if (nationId == null || nationId.isBlank()) throw new IllegalArgumentException("nationId required");
            for (double v : new double[]{stability,economy,food,trust})
                if (!Double.isFinite(v) || v < 0 || v > 100) throw new IllegalArgumentException("signals must be finite values in [0,100]");
        }
    }
    public record Proposal(String nationId, String policy, double priority, String rationale) {}
    private static final Map<String,Double> POLICY_WEIGHTS = Map.of("humanitarian",1.0,"reform",0.9,"protect_economy",0.85,"cooperate",0.8,"assertive_diplomacy",0.65);
    public List<Proposal> evaluate(List<Signal> signals) {
        List<Proposal> result = new ArrayList<>();
        for (Signal s : signals) {
            double foodGap=100-s.food(), economyGap=100-s.economy(), stabilityGap=100-s.stability(), trustGap=100-s.trust();
            String policy; double priority; String reason;
            if (foodGap >= 35) { policy="humanitarian"; priority=foodGap; reason="food security gap"; }
            else if (economyGap >= 35) { policy="protect_economy"; priority=economyGap; reason="economic resilience gap"; }
            else if (stabilityGap >= 35) { policy="reform"; priority=stabilityGap; reason="governance stability gap"; }
            else if (trustGap >= 40) { policy="cooperate"; priority=trustGap; reason="diplomatic trust gap"; }
            else { policy="cooperate"; priority=20; reason="maintain cooperative baseline"; }
            result.add(new Proposal(s.nationId(),policy,priority*POLICY_WEIGHTS.get(policy),reason));
        }
        result.sort(Comparator.comparingDouble(Proposal::priority).reversed().thenComparing(Proposal::nationId));
        return List.copyOf(result);
    }
    public static void main(String[] args) {
        Coordinator c=new Coordinator();
        if(args.length>0 && args[0].equals("--self-test")) {
            var proposals=c.evaluate(List.of(new Signal("nation-a",70,70,20,60),new Signal("nation-b",80,30,80,50)));
            if(!proposals.get(0).policy().equals("humanitarian") || proposals.size()!=2) throw new IllegalStateException("coordinator self-test failed");
            System.out.println("ARES coordinator self-test passed"); return;
        }
        System.out.println("ARES LEGION coordinator ready; pass --self-test to verify policy ranking.");
    }
}
