pub enum Shape { Circle(f64), Rect(f64, f64) }
pub fn area(s: &Shape) -> f64 { match s { Shape::Circle(r) => std::f64::consts::PI * r * r, Shape::Rect(w,h) => w * h } }
