pub fn build(self) -> Config { Config { host: self.host.unwrap_or_else(|| "localhost".into()), port: self.port.unwrap_or(8080) } }
