#[path = "exercise.rs"]
mod exercise;
use exercise::*;

#[test]
fn test_main() {
let a = Point{x:0,y:0}; let b = Point{x:3,y:4};
assert!((dist(&a,&b) - 5.0).abs() < 0.01);
}
