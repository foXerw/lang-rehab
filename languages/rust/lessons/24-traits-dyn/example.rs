pub trait Animal { fn speak(&self) -> String; }
pub struct Cat;
impl Animal for Cat { fn speak(&self) -> String { "Meow".into() } }
pub fn make_cat() -> Box<dyn Animal> { Box::new(Cat) }
