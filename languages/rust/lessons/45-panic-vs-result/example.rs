pub fn safe_get(v: &[i32], i: usize) -> i32 { v.get(i).copied().unwrap_or(0) }
