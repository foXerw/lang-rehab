pub fn find_even(v: &[i32]) -> Option<i32> { v.iter().find(|&&x| x%2==0).copied() }
