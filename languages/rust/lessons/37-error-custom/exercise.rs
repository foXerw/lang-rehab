#[derive(Debug, PartialEq)]
pub enum AppError { Empty, TooLong }
pub fn validate(s: &str) -> Result<(), AppError> {
    // TODO
    Ok(())
}
