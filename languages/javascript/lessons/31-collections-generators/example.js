function* evenGen(n) { for (let i = 0; i < n; i += 2) yield i; }
module.exports = { evenGen };