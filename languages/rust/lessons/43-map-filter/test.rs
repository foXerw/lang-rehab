#[path = "exercise.rs"]
mod exercise;
use exercise::*;

#[test]
fn test_main() {
assert_eq!(sum_squares_evens(&[1,2,3,4]), 4+16);
}
