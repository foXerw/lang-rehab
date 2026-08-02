impl From<Cm> for Inch { fn from(c: Cm) -> Self { Inch(c.0 / 2.54) } }
