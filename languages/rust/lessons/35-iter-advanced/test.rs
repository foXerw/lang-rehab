#[path = "exercise.rs"]
mod exercise;
use exercise::*;

#[test]
fn test_main() {
assert_eq!(indexed_evens(&[1,2,3,4]), vec![(1,2),(3,4)]);
}
