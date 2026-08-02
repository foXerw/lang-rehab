#[path = "exercise.rs"]
mod exercise;
use exercise::*;

#[test]
fn test_main() {
assert!(validate("hello").is_ok());
assert_eq!(validate(""), Err(AppError::Empty));
}
