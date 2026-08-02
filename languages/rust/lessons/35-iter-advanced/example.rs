pub fn indexed_evens(v: &[i32]) -> Vec<(usize, i32)> { v.iter().enumerate().filter(|(_, &x)| x%2==0).map(|(i,&x)| (i, x)).collect() }
