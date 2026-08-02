pub fn sum_squares_evens(v: &[i32]) -> i32 { v.iter().filter(|&&x| x%2==0).map(|&x| x*x).sum() }
