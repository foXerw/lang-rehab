#[path = "exercise.rs"]
mod exercise;
use exercise::*;

#[test]
fn test_main() {
let f = to_feet(Meters(1.0));
assert!((f.0 - 3.281).abs() < 0.01);
}
