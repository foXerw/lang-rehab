#[path = "exercise.rs"]
mod exercise;
use exercise::*;

#[test]
fn test_main() {
assert_eq!(longest("hello", "hi"), "hello");
assert_eq!(longest("ab", "world"), "world");
}
