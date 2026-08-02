pub fn apply_twice<F: Fn(i32)->i32>(f: F, x: i32) -> i32 { f(f(x)) }
