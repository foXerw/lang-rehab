pub struct Config { pub host: String, pub port: u16 }
pub struct ConfigBuilder { host: Option<String>, port: Option<u16> }
impl ConfigBuilder {
    pub fn new() -> Self { ConfigBuilder { host: None, port: None } }
    pub fn host(mut self, h: &str) -> Self { self.host = Some(h.into()); self }
    pub fn port(mut self, p: u16) -> Self { self.port = Some(p); self }
    pub fn build(self) -> Config {
        // TODO: Config { host: self.host.unwrap_or_else(|| "localhost".into()), port: self.port.unwrap_or(8080) }
        Config { host: String::new(), port: 0 }
    }
}
