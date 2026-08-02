#[path = "exercise.rs"]
mod exercise;
use exercise::*;

#[test]
fn test_main() {
assert_eq!(greet("Ada"), "Hello, Ada!");
assert_eq!(greet("World"), "Hello, World!");
}
