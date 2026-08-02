#[path = "exercise.rs"]
mod exercise;
use exercise::*;

#[test]
fn test_main() {
assert_eq!(Dog.say_hello(), "Woof!");
}
