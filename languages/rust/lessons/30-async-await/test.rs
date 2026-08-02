#[path = "exercise.rs"]
mod exercise;
use exercise::*;

#[test]
fn test_main() {
let rt = tokio::runtime::Runtime::new().unwrap();
assert_eq!(rt.block_on(async_double(21)), 42);
}
