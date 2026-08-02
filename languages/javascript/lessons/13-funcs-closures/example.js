function makeCounter() { let n = 0; return () => ++n; }
module.exports = { makeCounter };