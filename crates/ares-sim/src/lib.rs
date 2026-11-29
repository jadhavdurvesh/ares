//! ARES Rust analytical kernel. Python remains the canonical transition engine.
#[derive(Debug,Clone,Copy,PartialEq)]
pub struct Indicators { pub stability:f64, pub prosperity:f64, pub cohesion:f64, pub resilience:f64 }
impl Indicators {
 pub fn valid(&self)->bool { [self.stability,self.prosperity,self.cohesion,self.resilience].iter().all(|v|v.is_finite() && (0.0..=100.0).contains(v)) }
 pub fn composite_score(&self)->Option<f64> { if !self.valid(){return None} Some(self.stability*0.30+self.prosperity*0.30+self.cohesion*0.20+self.resilience*0.20) }
 pub fn systemic_risk(&self)->Option<f64> { self.composite_score().map(|s|100.0-s) }
}
#[derive(Debug,Clone,Copy)]
pub struct Link { pub source:usize,pub target:usize,pub trust:f64,pub tension:f64,pub trade_dependency:f64 }
#[derive(Debug,PartialEq)]
pub enum KernelError { InvalidNode,SelfLink,InvalidMetric }
pub fn weighted_degree(node:usize,node_count:usize,links:&[Link])->Result<f64,KernelError>{
 if node>=node_count{return Err(KernelError::InvalidNode)}
 let mut total=0.0;
 for edge in links {
  if edge.source>=node_count||edge.target>=node_count||edge.source==edge.target{return Err(KernelError::InvalidNode)}
  if [edge.trust,edge.tension,edge.trade_dependency].iter().any(|v|!v.is_finite()||!(0.0..=100.0).contains(v)){return Err(KernelError::InvalidMetric)}
  if edge.source==node||edge.target==node {total+=edge.trust*0.45+(100.0-edge.tension)*0.35+edge.trade_dependency*0.20;}
 }
 Ok(total)
}
pub fn network_exposure(node:usize,node_count:usize,links:&[Link])->Result<f64,KernelError>{
 let degree=weighted_degree(node,node_count,links)?;
 let possible=(node_count.saturating_sub(1)) as f64;
 if possible==0.0{return Ok(0.0)}
 Ok((degree/possible).clamp(0.0,100.0))
}
#[cfg(test)] mod tests {
 use super::*;
 #[test] fn score_is_weighted_and_bounded(){let x=Indicators{stability:80.0,prosperity:60.0,cohesion:70.0,resilience:90.0};assert_eq!(x.composite_score(),Some(73.0));}
 #[test] fn invalid_values_are_rejected(){let x=Indicators{stability:101.0,prosperity:60.0,cohesion:70.0,resilience:90.0};assert_eq!(x.composite_score(),None);}
 #[test] fn relationship_network_is_weighted(){let links=[Link{source:0,target:1,trust:80.0,tension:20.0,trade_dependency:60.0}];assert!(weighted_degree(0,2,&links).unwrap()>70.0);}
 #[test] fn unknown_node_fails(){assert_eq!(weighted_degree(3,2,&[]),Err(KernelError::InvalidNode));}
}
