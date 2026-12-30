#[derive(Debug, PartialEq)]
pub enum AppError { Empty, TooLong }
pub fn validate(s: &str) -> Result<(), AppError> {
    if s.is_empty() { Err(AppError::Empty) } else if s.len() > 100 { Err(AppError::TooLong) } else { Ok(()) }
}
