const assert = require("assert");
const { nodeVersion } = require("./exercise.js");
try {
    assert.strictEqual(typeof nodeVersion(), "string");
    assert.ok(nodeVersion().length > 0);
    console.log("PASS");
} catch (e) { console.log("FAIL: " + e.message); process.exit(1); }