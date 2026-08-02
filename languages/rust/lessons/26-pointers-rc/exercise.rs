use std::rc::Rc;
pub fn shared_pair() -> (Rc<String>, Rc<String>) {
    // TODO
    let s = Rc::new(String::new()); (s.clone(), s)
}
