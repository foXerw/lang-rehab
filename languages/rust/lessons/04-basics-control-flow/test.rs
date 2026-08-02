#[path = "exercise.rs"]
mod exercise;
use exercise::*;

#[test]
fn test_main() {
assert_eq!(fizzbuzz(1), "1");
assert_eq!(fizzbuzz(3), "Fizz");
assert_eq!(fizzbuzz(15), "FizzBuzz");
}
