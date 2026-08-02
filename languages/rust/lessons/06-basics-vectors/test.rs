#[path = "exercise.rs"]
mod exercise;
use exercise::*;

#[test]
fn test_main() {
assert_eq!(sum_vec(&[1,2,3]), 6);
assert_eq!(sum_vec(&[]), 0);
}
