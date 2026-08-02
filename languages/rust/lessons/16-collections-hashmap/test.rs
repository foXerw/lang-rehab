#[path = "exercise.rs"]
mod exercise;
use exercise::*;

#[test]
fn test_main() {
let r = word_count("hello world hello");
assert_eq!(r["hello"], 2);
assert_eq!(r["world"], 1);
}
