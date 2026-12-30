pub struct Point { pub x: i32, pub y: i32 }
pub fn dist(a: &Point, b: &Point) -> f64 { ((a.x as f64 - b.x as f64).powi(2) + (a.y as f64 - b.y as f64).powi(2)).sqrt() }
