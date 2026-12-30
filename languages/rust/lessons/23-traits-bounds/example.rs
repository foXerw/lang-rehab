pub fn largest<T: PartialOrd>(v: &[T]) -> Option<&T> { v.iter().reduce(|a, b| if b > a { b } else { a }) }
