pub trait Container { type Item; fn first(&self) -> Option<&Self::Item>; }
pub struct VecContainer<T>(pub Vec<T>);
impl<T> Container for VecContainer<T> {
    type Item = T;
    fn first(&self) -> Option<&T> {
        // TODO: self.0.first()
        None
    }
}
