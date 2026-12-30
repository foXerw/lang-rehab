use std::sync::{Arc, Mutex};
pub fn safe_increment() -> i32 {
    let c = Arc::new(Mutex::new(0));
    let c2 = c.clone();
    let h = std::thread::spawn(move || { *c2.lock().unwrap() += 1; });
    h.join().unwrap();
    let result = *c.lock().unwrap();
    result
}
