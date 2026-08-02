#[path = "exercise.rs"]
mod exercise;
use exercise::*;

#[test]
fn test_main() {
assert_eq!(add(2, 3), 5);
assert_eq!(add(-1, 1), 0);
}
