package org.ares;
import static org.junit.jupiter.api.Assertions.*;
import java.util.List;
import org.junit.jupiter.api.Test;
class CoordinatorTest {
 private final Coordinator c=new Coordinator();
 @Test void humanitarianNeedsRankFirst(){var b=c.coordinate("test",List.of(new Coordinator.Signal("a",70,70,20,60),new Coordinator.Signal("b",80,30,80,50)));assertEquals(2,b.proposals().size());assertEquals(Coordinator.Policy.HUMANITARIAN_SUPPORT,b.proposals().get(0).policy());assertEquals(1,b.proposals().get(0).rank());}
 @Test void healthyNationGetsBaseline(){var p=c.evaluate(List.of(new Coordinator.Signal("stable",90,90,90,90)));assertEquals(Coordinator.Policy.STATUS_QUO,p.get(0).policy());}
 @Test void orderingIsIndependentOfInputOrder(){var a=new Coordinator.Signal("a",40,80,90,90);var b=new Coordinator.Signal("b",80,30,90,90);assertEquals(c.evaluate(List.of(a,b)).stream().map(Coordinator.Proposal::proposalId).toList(),c.evaluate(List.of(b,a)).stream().map(Coordinator.Proposal::proposalId).toList());}
 @Test void duplicateNationsRejected(){var s=new Coordinator.Signal("same",80,80,80,80);assertThrows(IllegalArgumentException.class,()->c.evaluate(List.of(s,s)));}
 @Test void invalidAndNonFiniteMetricsRejected(){assertThrows(IllegalArgumentException.class,()->new Coordinator.Signal("bad",101,80,80,80));assertThrows(IllegalArgumentException.class,()->new Coordinator.Signal("nan",Double.NaN,80,80,80));}
 @Test void outputsAndEvidenceAreImmutable(){var b=c.coordinate("x",List.of(new Coordinator.Signal("a",80,80,20,80)));assertThrows(UnsupportedOperationException.class,()->b.proposals().clear());assertThrows(UnsupportedOperationException.class,()->b.proposals().get(0).evidence().put("x",1.0));}
 @Test void oneRankedProposalPerNation(){var b=c.coordinate("y",List.of(new Coordinator.Signal("a",30,40,20,10),new Coordinator.Signal("b",80,80,80,80),new Coordinator.Signal("c",50,90,90,90)));assertEquals(3,b.proposals().size());assertEquals(List.of(1,2,3),b.proposals().stream().map(Coordinator.Proposal::rank).toList());}
 @Test void proposalIncludesEvidenceAndRationale(){var p=c.evaluate(List.of(new Coordinator.Signal("food-crisis",80,80,10,80))).get(0);assertEquals("default-scenario:food-crisis:humanitarian_support",p.proposalId());assertTrue(p.rationale().contains("Food security"));assertEquals(10.0,p.evidence().get("food_security"));assertTrue(p.confidence()>.5&&p.confidence()<1);}
}