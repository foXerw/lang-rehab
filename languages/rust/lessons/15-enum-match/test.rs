#[path = "exercise.rs"]
mod exercise;
use exercise::*;

#[test]
fn test_main() {
assert_eq!(describe(Some(5)), "positive");
assert_eq!(describe(Some(0)), "zero");
assert_eq!(describe(None), "missing");
}
