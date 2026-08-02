function describe(v) { return Array.isArray(v) ? "array" : typeof v; }
module.exports = { describe };