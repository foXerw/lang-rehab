const assert = require("assert");
const { safeDivide } = require("./exercise.js");
try {
    assert.strictEqual(safeDivide(10, 2), 5);
    assert.strictEqual(safeDivide(10, 0), null);
    console.log("PASS");
} catch (e) { console.log("FAIL: " + e.message); process.exit(1); }