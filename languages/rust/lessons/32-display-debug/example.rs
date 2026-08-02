impl std::fmt::Display for Money { fn fmt(&self, f: &mut std::fmt::Formatter) -> std::fmt::Result { write!(f, "${:.2}", self.0) } }
