const http = require("http"); function createServer() { return http.createServer((req, res) => res.end("ok")); }
module.exports = { createServer };