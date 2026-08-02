#[path = "exercise.rs"]
mod exercise;
use exercise::*;

#[test]
fn test_main() {
assert!(is_valid_id("user123"));
assert!(!is_valid_id(""));
assert!(!is_valid_id("a b"));
}
