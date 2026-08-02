function blockScoped() { let x = 1; { let x = 2; } return x; }
module.exports = { blockScoped };