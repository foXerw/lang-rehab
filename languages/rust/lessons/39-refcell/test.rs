#[path = "exercise.rs"]
mod exercise;
use exercise::*;

#[test]
fn test_main() {
let c = RefCell::new(0);
increment(&c); increment(&c);
assert_eq!(*c.borrow(), 2);
}
