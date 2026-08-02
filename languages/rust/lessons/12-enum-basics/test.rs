#[path = "exercise.rs"]
mod exercise;
use exercise::*;

#[test]
fn test_main() {
assert!((area(&Shape::Circle(1.0)) - std::f64::consts::PI).abs() < 0.01);
assert!((area(&Shape::Rect(3.0, 4.0)) - 12.0).abs() < 0.01);
}
