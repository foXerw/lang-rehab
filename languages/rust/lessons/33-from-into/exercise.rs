pub struct Cm(pub f64);
pub struct Inch(pub f64);
impl From<Cm> for Inch {
    fn from(c: Cm) -> Self {
        // TODO: Inch(c.0 / 2.54)
        Inch(0.0)
    }
}
