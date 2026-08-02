#[path = "exercise.rs"]
mod exercise;
use exercise::*;

#[test]
fn test_main() {
assert_eq!(initials("Ada Lovelace"), "AL");
assert_eq!(initials("Linus Torvalds"), "LT");
}
