#[path = "exercise.rs"]
mod exercise;
use exercise::*;

#[test]
fn test_main() {
assert_eq!(parse_double("21"), Ok(42));
assert!(parse_double("x").is_err());
}
