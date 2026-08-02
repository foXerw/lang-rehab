function safeDivide(a, b) { try { return a / b; } catch { return null; } }
module.exports = { safeDivide };