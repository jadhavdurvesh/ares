//! ARES deterministic simulation-kernel boundary.
//! Python remains the reference implementation until golden parity tests pass.

#[derive(Debug, Clone, PartialEq)]
pub struct Indicators {
    pub stability: f64,
    pub prosperity: f64,
}

impl Indicators {
    pub fn valid(&self) -> bool {
        (0.0..=100.0).contains(&self.stability)
            && (0.0..=100.0).contains(&self.prosperity)
    }
}

#[cfg(test)]
mod tests {
    use super::*;
    #[test]
    fn indicators_are_bounded() {
        assert!(Indicators { stability: 75.0, prosperity: 60.0 }.valid());
        assert!(!Indicators { stability: 110.0, prosperity: 60.0 }.valid());
    }
}
