use std::rc::Rc;
pub fn shared_pair() -> (Rc<String>, Rc<String>) { let s: Rc<String> = Rc::new("shared".into()); (s.clone(), s) }
