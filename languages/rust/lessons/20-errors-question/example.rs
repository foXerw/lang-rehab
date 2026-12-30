pub fn parse_double(s: &str) -> Result<i32, String> {
    let n: i32 = s.parse::<i32>().map_err(|e: std::num::ParseIntError| e.to_string())?;
    Ok(n * 2)
}
