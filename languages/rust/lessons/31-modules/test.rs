#[path = "exercise.rs"]
mod exercise;
use exercise::*;

#[test]
fn test_main() {
assert!(mod_path().contains("_31"));  // module path contains lesson name
}
