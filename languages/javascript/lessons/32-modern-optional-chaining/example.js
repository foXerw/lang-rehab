function safeGet(obj, path) { return path.split(".").reduce((acc, key) => acc?.[key], obj); }
module.exports = { safeGet };