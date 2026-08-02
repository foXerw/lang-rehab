#[path = "exercise.rs"]
mod exercise;
use exercise::*;

#[test]
fn test_main() {
assert_eq!(parse_pos("42"), Ok(42));
assert!(parse_pos("-1").is_err());
}
