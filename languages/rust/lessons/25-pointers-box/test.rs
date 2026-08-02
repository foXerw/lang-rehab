#[path = "exercise.rs"]
mod exercise;
use exercise::*;

#[test]
fn test_main() {
let b = boxed(42); assert_eq!(*b, 42);
}
