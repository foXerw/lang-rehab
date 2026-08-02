use std::collections::HashMap;
pub fn word_count(text: &str) -> HashMap<String, u32> {
    let mut m = HashMap::new();
    for w in text.split_whitespace() { *m.entry(w.into()).or_insert(0) += 1; }
    m
}
