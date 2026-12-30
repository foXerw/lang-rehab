#[path = "exercise.rs"]
mod exercise;

use std::future::Future;
use std::task::{Context, Poll, Waker};

#[test]
fn doubles_without_io() {
    // No runtime needed here: this calculation has no suspension points.
    let mut ctx = Context::from_waker(Waker::noop());
    for n in [21, 0, -4] {
        let mut future = std::pin::pin!(exercise::async_double(n));
        assert_eq!(future.as_mut().poll(&mut ctx), Poll::Ready(2 * n));
    }
}
