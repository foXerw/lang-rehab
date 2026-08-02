#[path = "exercise.rs"]
mod exercise;
use exercise::*;

#[test]
fn test_main() {
assert_eq!(largest(&[1,5,3]), Some(&5));
assert_eq!(largest(&["a","z","m"]), Some(&"z"));
}
