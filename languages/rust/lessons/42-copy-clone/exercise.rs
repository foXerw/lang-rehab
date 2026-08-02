#[derive(Clone, Copy)]
pub struct Color { pub r: u8, pub g: u8, pub b: u8 }
pub fn invert(c: Color) -> Color {
    // TODO: Color { r: 255-c.r, g: 255-c.g, b: 255-c.b }
    c
}
