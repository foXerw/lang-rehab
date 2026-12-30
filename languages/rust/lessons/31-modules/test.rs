#[path = "exercise.rs"]
mod exercise;
use exercise::*;

#[test]
fn test_main() {
assert_eq!(mod_path(), format!("{}::exercise", module_path!()));
}
