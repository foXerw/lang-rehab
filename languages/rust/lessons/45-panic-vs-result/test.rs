#[path = "exercise.rs"]
mod exercise;
use exercise::*;

#[test]
fn test_main() {
assert_eq!(safe_get(&[1,2,3], 1), 2);
assert_eq!(safe_get(&[1,2,3], 10), 0);
}
