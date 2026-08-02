#[path = "exercise.rs"]
mod exercise;
use exercise::*;

#[test]
fn test_main() {
let i: Inch = Cm(2.54).into();
assert!((i.0 - 1.0).abs() < 0.01);
}
