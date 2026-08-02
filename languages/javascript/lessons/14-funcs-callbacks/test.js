const assert = require("assert");
const { applyFn } = require("./exercise.js");
try {
    assert.strictEqual(applyFn(x => x * 2, 5), 10);
    console.log("PASS");
} catch (e) { console.log("FAIL: " + e.message); process.exit(1); }