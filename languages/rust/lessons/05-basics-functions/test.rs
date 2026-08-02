#[path = "exercise.rs"]
mod exercise;
use exercise::*;

#[test]
fn test_main() {
assert_eq!(max_of(3, 5), 5);
assert_eq!(max_of(10, 2), 10);
}
