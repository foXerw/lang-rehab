pub fn parse_pos(s: &str) -> Result<i32, String> {
    let n: i32 = s.parse::<i32>().map_err(|e| e.to_string())?;
    if n > 0 { Ok(n) } else { Err("not positive".into()) }
}
