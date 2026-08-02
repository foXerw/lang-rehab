#[path = "exercise.rs"]
mod exercise;
use exercise::*;

#[test]
fn test_main() {
assert_eq!(double_all(&[1,2,3]), vec![2,4,6]);
}
