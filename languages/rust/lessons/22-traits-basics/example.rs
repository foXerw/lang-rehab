pub trait Greet { fn say_hello(&self) -> String; }
pub struct Dog;
impl Greet for Dog { fn say_hello(&self) -> String { "Woof!".into() } }
