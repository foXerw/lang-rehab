#[derive(Default)]
pub struct Settings { pub name: String, pub port: u16 }
pub fn defaults() -> Settings {
    // TODO: Settings::default()
    Settings { name: "".into(), port: 80 }
}
