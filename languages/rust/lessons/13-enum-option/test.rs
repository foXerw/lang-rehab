#[path = "exercise.rs"]
mod exercise;
use exercise::*;

#[test]
fn test_main() {
assert_eq!(find_even(&[1,3,4,5]), Some(4));
assert_eq!(find_even(&[1,3,5]), None);
}
