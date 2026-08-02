#[path = "exercise.rs"]
mod exercise;
use exercise::*;

#[test]
fn test_main() {
assert_eq!(sum_slice(&[1,2,3,4]), 10);
}
