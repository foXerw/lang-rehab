#[path = "exercise.rs"]
mod exercise;
use exercise::*;

#[test]
fn test_main() {
let c = Color { r: 100, g: 50, b: 200 };
let inv = invert(c);
assert_eq!(inv.r, 155);
assert_eq!(inv.g, 205);
assert_eq!(inv.b, 55);
}
