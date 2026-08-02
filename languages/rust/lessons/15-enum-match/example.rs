pub fn describe(o: Option<i32>) -> String { match o { Some(n) if n > 0 => "positive".into(), Some(0) => "zero".into(), Some(_) => "negative".into(), None => "missing".into() } }
