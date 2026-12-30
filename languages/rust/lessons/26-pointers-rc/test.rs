#[path = "exercise.rs"]
mod exercise;
use exercise::*;
use std::rc::Rc;

#[test]
fn test_main() {
let (a, b) = shared_pair(); assert_eq!(&*a, "shared"); assert_eq!(&*a, &*b); assert_eq!(Rc::strong_count(&a), 2);
}
