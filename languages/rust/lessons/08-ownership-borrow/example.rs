pub fn first_word_len(s: &str) -> usize { s.split_whitespace().next().map(|w| w.len()).unwrap_or(0) }
