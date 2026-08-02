#[path = "exercise.rs"]
mod exercise;
use exercise::*;

#[test]
fn test_main() {
let c = VecContainer(vec![1, 2, 3]);
assert_eq!(c.first(), Some(&1));
}
