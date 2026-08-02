pub trait Animal { fn speak(&self) -> String; }
pub struct Cat;
impl Animal for Cat {
    fn speak(&self) -> String {
        // TODO
        String::new()
    }
}
pub fn make_cat() -> Box<dyn Animal> { Box::new(Cat) }
