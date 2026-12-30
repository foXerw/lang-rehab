#[path = "exercise.rs"]
mod exercise;
use exercise::*;

#[test]
fn test_main() {
assert!(validate("hello").is_ok());
assert_eq!(validate(&"x".repeat(101)), Err(AppError::TooLong));
assert_eq!(validate(""), Err(AppError::Empty));
}
