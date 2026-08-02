#[path = "exercise.rs"]
mod exercise;
use exercise::*;

#[test]
fn test_main() {
assert_eq!(longer("hello", "hi"), "hello");
assert_eq!(longer("a", "bb"), "bb");
}
