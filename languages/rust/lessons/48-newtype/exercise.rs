pub struct Meters(pub f64);
pub struct Feet(pub f64);
pub fn to_feet(m: Meters) -> Feet {
    // TODO: Feet(m.0 * 3.281)
    Feet(0.0)
}
