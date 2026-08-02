pub struct Money(pub f64);
impl std::fmt::Display for Money {
    fn fmt(&self, f: &mut std::fmt::Formatter) -> std::fmt::Result {
        // TODO: write!(f, "${:.2}", self.0)
        write!(f, "")
    }
}
