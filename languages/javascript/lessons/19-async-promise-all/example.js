async function doubleAll(values) { return Promise.all(values.map(async v => v * 2)); }
module.exports = { doubleAll };