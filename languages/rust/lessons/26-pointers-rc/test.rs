#[path = "exercise.rs"]
mod exercise;
use exercise::*;

#[test]
fn test_main() {
let (a, b) = shared_pair(); assert_eq!(&*a, &*b); assert_eq!(Rc::strong_count(&a), 2);
}
