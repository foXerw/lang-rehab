#[path = "exercise.rs"]
mod exercise;
use exercise::*;

#[test]
fn test_main() {
assert_eq!(sum_evens(&[1,2,3,4,5,6]), 12);
}
