#[path = "exercise.rs"]
mod exercise;
use exercise::*;

#[test]
fn test_main() {
assert_eq!(format_time(9, 5), "09:05");
assert_eq!(format_time(14, 30), "14:30");
}
