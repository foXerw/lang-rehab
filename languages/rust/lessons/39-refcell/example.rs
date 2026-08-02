use std::cell::RefCell;
pub fn increment(c: &RefCell<i32>) { *c.borrow_mut() += 1; }
