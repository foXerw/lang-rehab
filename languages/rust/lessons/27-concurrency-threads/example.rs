use std::thread;
pub fn run_thread() -> i32 { thread::spawn(|| 42).join().unwrap() }
