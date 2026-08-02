use std::sync::mpsc;
pub fn send_recv() -> String { let (tx, rx) = mpsc::channel(); tx.send("hello".into()).unwrap(); rx.recv().unwrap() }
