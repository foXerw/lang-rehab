#[path = "exercise.rs"]
mod exercise;
use exercise::*;

#[test]
fn test_main() {
let s = defaults();
assert_eq!(s.name, "");
assert_eq!(s.port, 0);
}
