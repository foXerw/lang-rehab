#[derive(Default)]
pub struct Settings { pub name: String, pub port: u16 }
pub fn defaults() -> Settings { Settings::default() }
