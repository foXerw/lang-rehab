#[path = "exercise.rs"]
mod exercise;
use exercise::*;

#[test]
fn test_main() {
assert_eq!(first_word_len("hello world"), 5);
assert_eq!(first_word_len("hi"), 2);
}
