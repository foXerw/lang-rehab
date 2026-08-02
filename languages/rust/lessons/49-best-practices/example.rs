pub fn is_valid_id(s: &str) -> bool { !s.is_empty() && s.chars().all(|c| c.is_alphanumeric()) && s.len() <= 20 }
