const path = require("path"); function getExt(f) { return path.extname(f); }
module.exports = { getExt };