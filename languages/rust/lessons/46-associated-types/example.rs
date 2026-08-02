impl<T> Container for VecContainer<T> { type Item = T; fn first(&self) -> Option<&T> { self.0.first() } }
