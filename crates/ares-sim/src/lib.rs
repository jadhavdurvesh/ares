//! ARES analytical kernel.
//!
//! Rust owns deterministic, read-only analysis of OLYMPUS snapshots. Python
//! remains the canonical world-transition engine; this crate never mutates it.
use std::collections::{BTreeMap, BTreeSet};

#[derive(Debug, Clone, Copy, PartialEq)]
pub struct Indicators {
    pub stability: f64,
    pub prosperity: f64,
    pub cohesion: f64,
    pub resilience: f64,
}

impl Indicators {
    pub fn valid(&self) -> bool {
        [self.stability, self.prosperity, self.cohesion, self.resilience]
            .iter()
            .all(|v| v.is_finite() && (0.0..=100.0).contains(v))
    }

    pub fn composite_score(&self) -> Option<f64> {
        if !self.valid() { return None; }
        Some(self.stability * 0.30 + self.prosperity * 0.30
            + self.cohesion * 0.20 + self.resilience * 0.20)
    }

    pub fn systemic_risk(&self) -> Option<f64> {
        self.composite_score().map(|score| 100.0 - score)
    }
}

#[derive(Debug, Clone, Copy, PartialEq)]
pub struct Link {
    pub source: usize,
    pub target: usize,
    pub trust: f64,
    pub tension: f64,
    pub trade_dependency: f64,
}

#[derive(Debug, Clone, PartialEq)]
pub enum KernelError {
    InvalidNode,
    SelfLink,
    InvalidMetric,
    DuplicateNation(String),
    DuplicateRelationship(String, String),
    UnknownNation(String),
    EmptyWorld,
}

#[derive(Debug, Clone, Copy, PartialEq)]
pub struct NationIndicators {
    pub government_stability: f64,
    pub public_support: f64,
    pub economic_health: f64,
    pub infrastructure_resilience: f64,
    pub food_security: f64,
    pub energy_security: f64,
    pub social_cohesion: f64,
    pub diplomatic_trust: f64,
    pub humanitarian_capacity: f64,
}

impl NationIndicators {
    pub fn valid(&self) -> bool {
        [
            self.government_stability, self.public_support, self.economic_health,
            self.infrastructure_resilience, self.food_security, self.energy_security,
            self.social_cohesion, self.diplomatic_trust, self.humanitarian_capacity,
        ].iter().all(|v| v.is_finite() && (0.0..=100.0).contains(v))
    }

    /// Equal-weight composite, matching the OLYMPUS nation score definition.
    pub fn composite_score(&self) -> Option<f64> {
        if !self.valid() { return None; }
        let total = self.government_stability + self.public_support
            + self.economic_health + self.infrastructure_resilience
            + self.food_security + self.energy_security + self.social_cohesion
            + self.diplomatic_trust + self.humanitarian_capacity;
        Some(total / 9.0)
    }

    /// Domestic pressure proxy, aligned with OLYMPUS's reference formula.
    pub fn domestic_pressure(&self) -> Option<f64> {
        if !self.valid() { return None; }
        Some(
            (100.0 - self.public_support) * 0.45
            + (100.0 - self.food_security) * 0.25
            + (100.0 - self.economic_health) * 0.30
        )
    }
}

#[derive(Debug, Clone, PartialEq)]
pub struct NationSnapshot {
    pub id: String,
    pub indicators: NationIndicators,
}

#[derive(Debug, Clone, PartialEq)]
pub struct Relationship {
    pub a: String,
    pub b: String,
    pub trust: f64,
    pub tension: f64,
    pub trade_dependency: f64,
}

impl Relationship {
    fn valid(&self) -> bool {
        self.a != self.b
            && [self.trust, self.tension, self.trade_dependency]
                .iter().all(|v| v.is_finite() && (0.0..=100.0).contains(v))
    }
}

#[derive(Debug, Clone, PartialEq)]
pub struct WorldSnapshot {
    pub turn: u32,
    pub nations: Vec<NationSnapshot>,
    pub relationships: Vec<Relationship>,
}

#[derive(Debug, Clone, PartialEq)]
pub struct NationAssessment {
    pub nation_id: String,
    pub composite_score: f64,
    pub domestic_pressure: f64,
    pub network_exposure: f64,
    pub diplomatic_isolation: f64,
    pub systemic_risk: f64,
}

#[derive(Debug, Clone, PartialEq)]
pub struct WorldAssessment {
    pub turn: u32,
    pub average_score: f64,
    pub average_tension: f64,
    pub average_trade_dependency: f64,
    pub nations: Vec<NationAssessment>,
}

fn clamp(value: f64) -> f64 {
    value.clamp(0.0, 100.0)
}

fn relationship_weight(trust: f64, tension: f64, trade_dependency: f64) -> f64 {
    trust * 0.45 + (100.0 - tension) * 0.35 + trade_dependency * 0.20
}

/// Weighted degree for a zero-based node in a compact indexed graph.
pub fn weighted_degree(
    node: usize,
    node_count: usize,
    links: &[Link],
) -> Result<f64, KernelError> {
    if node >= node_count { return Err(KernelError::InvalidNode); }
    let mut total = 0.0;
    for edge in links {
        if edge.source >= node_count || edge.target >= node_count {
            return Err(KernelError::InvalidNode);
        }
        if edge.source == edge.target { return Err(KernelError::SelfLink); }
        if [edge.trust, edge.tension, edge.trade_dependency]
            .iter().any(|v| !v.is_finite() || !(0.0..=100.0).contains(v)) {
            return Err(KernelError::InvalidMetric);
        }
        if edge.source == node || edge.target == node {
            total += relationship_weight(edge.trust, edge.tension, edge.trade_dependency);
        }
    }
    Ok(total)
}

/// Mean relationship strength, normalized to [0, 100].
pub fn network_exposure(
    node: usize,
    node_count: usize,
    links: &[Link],
) -> Result<f64, KernelError> {
    let degree = weighted_degree(node, node_count, links)?;
    let possible = node_count.saturating_sub(1) as f64;
    if possible == 0.0 { return Ok(0.0); }
    Ok(clamp(degree / possible))
}

/// Analyze one immutable OLYMPUS snapshot. No simulation state is changed.
pub fn analyze_world(snapshot: &WorldSnapshot) -> Result<WorldAssessment, KernelError> {
    if snapshot.nations.is_empty() { return Err(KernelError::EmptyWorld); }

    let mut indices = BTreeMap::new();
    for (index, nation) in snapshot.nations.iter().enumerate() {
        if indices.insert(nation.id.as_str(), index).is_some() {
            return Err(KernelError::DuplicateNation(nation.id.clone()));
        }
        if !nation.indicators.valid() { return Err(KernelError::InvalidMetric); }
    }

    let mut seen = BTreeSet::new();
    let mut links = Vec::with_capacity(snapshot.relationships.len());
    let mut trust_totals = vec![0.0; snapshot.nations.len()];
    let mut trust_counts = vec![0usize; snapshot.nations.len()];

    for relation in &snapshot.relationships {
        if !relation.valid() {
            if relation.a == relation.b { return Err(KernelError::SelfLink); }
            return Err(KernelError::InvalidMetric);
        }
        let a = *indices.get(relation.a.as_str())
            .ok_or_else(|| KernelError::UnknownNation(relation.a.clone()))?;
        let b = *indices.get(relation.b.as_str())
            .ok_or_else(|| KernelError::UnknownNation(relation.b.clone()))?;
        let pair = if a < b { (a, b) } else { (b, a) };
        if !seen.insert(pair) {
            return Err(KernelError::DuplicateRelationship(
                relation.a.clone(), relation.b.clone()
            ));
        }
        trust_totals[a] += 100.0 - relation.trust;
        trust_totals[b] += 100.0 - relation.trust;
        trust_counts[a] += 1;
        trust_counts[b] += 1;
        links.push(Link {
            source: a, target: b, trust: relation.trust,
            tension: relation.tension, trade_dependency: relation.trade_dependency,
        });
    }

    let mut assessments = Vec::with_capacity(snapshot.nations.len());
    for (index, nation) in snapshot.nations.iter().enumerate() {
        let score = nation.indicators.composite_score().ok_or(KernelError::InvalidMetric)?;
        let pressure = nation.indicators.domestic_pressure().ok_or(KernelError::InvalidMetric)?;
        let exposure = network_exposure(index, snapshot.nations.len(), &links)?;
        let isolation = if trust_counts[index] == 0 { 100.0 }
            else { trust_totals[index] / trust_counts[index] as f64 };
        let risk = clamp((100.0 - score) * 0.55 + pressure * 0.25
            + isolation * 0.10 + (100.0 - exposure) * 0.10);
        assessments.push(NationAssessment {
            nation_id: nation.id.clone(), composite_score: score,
            domestic_pressure: pressure, network_exposure: exposure,
            diplomatic_isolation: isolation, systemic_risk: risk,
        });
    }

    let relationship_count = snapshot.relationships.len() as f64;
    let average_tension = if relationship_count == 0.0 { 0.0 }
        else { snapshot.relationships.iter().map(|r| r.tension).sum::<f64>() / relationship_count };
    let average_trade_dependency = if relationship_count == 0.0 { 0.0 }
        else { snapshot.relationships.iter().map(|r| r.trade_dependency).sum::<f64>() / relationship_count };
    let average_score = assessments.iter().map(|n| n.composite_score).sum::<f64>()
        / assessments.len() as f64;

    Ok(WorldAssessment {
        turn: snapshot.turn, average_score, average_tension,
        average_trade_dependency, nations: assessments,
    })
}

#[cfg(test)]
mod tests {
    use super::*;

    fn indicators() -> NationIndicators {
        NationIndicators {
            government_stability: 80.0, public_support: 70.0,
            economic_health: 60.0, infrastructure_resilience: 90.0,
            food_security: 75.0, energy_security: 65.0,
            social_cohesion: 70.0, diplomatic_trust: 55.0,
            humanitarian_capacity: 85.0,
        }
    }

    fn snapshot() -> WorldSnapshot {
        WorldSnapshot {
            turn: 12,
            nations: vec![
                NationSnapshot { id: "nation-a".into(), indicators: indicators() },
                NationSnapshot { id: "nation-b".into(), indicators: indicators() },
                NationSnapshot { id: "nation-c".into(), indicators: indicators() },
            ],
            relationships: vec![
                Relationship { a: "nation-a".into(), b: "nation-b".into(), trust: 80.0, tension: 20.0, trade_dependency: 60.0 },
                Relationship { a: "nation-b".into(), b: "nation-c".into(), trust: 50.0, tension: 40.0, trade_dependency: 30.0 },
            ],
        }
    }

    #[test]
    fn compact_indicator_score_is_weighted_and_bounded() {
        let x = Indicators { stability: 80.0, prosperity: 60.0, cohesion: 70.0, resilience: 90.0 };
        assert_eq!(x.composite_score(), Some(74.0));
    }

    #[test]
    fn compact_indicator_rejects_invalid_values() {
        let x = Indicators { stability: 101.0, prosperity: 60.0, cohesion: 70.0, resilience: 90.0 };
        assert_eq!(x.composite_score(), None);
    }

    #[test]
    fn nation_score_matches_equal_weight_reference() {
        assert!((indicators().composite_score().unwrap() - 72.2222222222).abs() < 1e-8);
    }

    #[test]
    fn domestic_pressure_matches_reference_formula() {
        assert!((indicators().domestic_pressure().unwrap() - 31.75).abs() < 1e-8);
    }

    #[test]
    fn relationship_network_is_weighted() {
        let links = [Link { source: 0, target: 1, trust: 80.0, tension: 20.0, trade_dependency: 60.0 }];
        assert!(weighted_degree(0, 2, &links).unwrap() > 70.0);
        assert_eq!(network_exposure(0, 2, &links).unwrap(), weighted_degree(0, 2, &links).unwrap());
    }

    #[test]
    fn invalid_graph_inputs_are_rejected() {
        let self_link = [Link { source: 0, target: 0, trust: 80.0, tension: 20.0, trade_dependency: 60.0 }];
        assert_eq!(weighted_degree(0, 1, &self_link), Err(KernelError::SelfLink));
        assert_eq!(weighted_degree(2, 2, &[]), Err(KernelError::InvalidNode));
    }

    #[test]
    fn full_world_analysis_returns_deterministic_scores() {
        let world = snapshot();
        let result = analyze_world(&world).unwrap();
        assert_eq!(result.turn, 12);
        assert_eq!(result.nations.len(), 3);
        assert_eq!(result.nations[0].nation_id, "nation-a");
        assert!(result.nations[0].systemic_risk.is_finite());
        assert!((result.nations[2].network_exposure - 24.75).abs() < 1e-8);
        assert_eq!(result.average_tension, 30.0);
    }

    #[test]
    fn analysis_rejects_unknown_and_duplicate_relationships() {
        let mut world = snapshot();
        world.relationships[0].a = "missing".into();
        assert_eq!(analyze_world(&world), Err(KernelError::UnknownNation("missing".into())));

        let mut world = snapshot();
        world.relationships.push(world.relationships[0].clone());
        assert!(matches!(analyze_world(&world), Err(KernelError::DuplicateRelationship(_, _))));
    }

    #[test]
    fn analysis_rejects_duplicate_nations_and_empty_worlds() {
        let mut world = snapshot();
        world.nations[1].id = world.nations[0].id.clone();
        assert!(matches!(analyze_world(&world), Err(KernelError::DuplicateNation(_))));
        assert_eq!(analyze_world(&WorldSnapshot { turn: 0, nations: vec![], relationships: vec![] }), Err(KernelError::EmptyWorld));
    }

    #[test]
    fn analysis_does_not_mutate_the_snapshot() {
        let world = snapshot();
        let before = world.clone();
        let _ = analyze_world(&world).unwrap();
        assert_eq!(world, before);
    }
}
