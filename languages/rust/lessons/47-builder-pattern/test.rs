#[path = "exercise.rs"]
mod exercise;
use exercise::*;

#[test]
fn test_main() {
let c = ConfigBuilder::new().host("example.com").port(3000).build();
assert_eq!(c.host, "example.com");
assert_eq!(c.port, 3000);
}
