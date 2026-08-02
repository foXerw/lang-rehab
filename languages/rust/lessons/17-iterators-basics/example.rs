pub fn sum_evens(v: &[i32]) -> i32 { v.iter().filter(|&&x| x%2==0).sum() }
