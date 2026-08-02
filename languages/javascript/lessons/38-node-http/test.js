const assert = require("assert");
const { createServer } = require("./exercise.js");
try {
    const s = createServer();
    assert.strictEqual(typeof s.listen, "function");
    s.close();
    console.log("PASS");
} catch (e) { console.log("FAIL: " + e.message); process.exit(1); }