pub fn pair_sums(a: &[i32], b: &[i32]) -> Vec<i32> { a.iter().zip(b).map(|(&x,&y)| x+y).collect() }
