#[path = "exercise.rs"]
mod exercise;
use exercise::*;

#[test]
fn test_main() {
assert_eq!(pair_sums(&[1,2,3], &[10,20,30]), vec![11,22,33]);
}
