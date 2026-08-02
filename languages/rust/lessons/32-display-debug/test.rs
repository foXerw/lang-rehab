#[path = "exercise.rs"]
mod exercise;
use exercise::*;

#[test]
fn test_main() {
assert_eq!(format!("{}", Money(42.5)), "$42.50");
}
