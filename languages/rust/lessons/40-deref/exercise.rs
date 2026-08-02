use std::ops::Deref;
pub struct MyBox<T>(pub T);
impl<T> Deref for MyBox<T> {
    type Target = T;
    fn deref(&self) -> &Self::Target {
        // TODO: &self.0
        &self.0
    }
}
