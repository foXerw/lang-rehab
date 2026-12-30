const assert = require("assert");
const { safeDivide } = require("./exercise.js");
try {
    assert.strictEqual(safeDivide(10, 2), 5);
    assert.strictEqual(safeDivide(10, 0), null);
    assert.strictEqual(safeDivide(0, 0), null);
    assert.strictEqual(safeDivide(6, -2), -3);
    console.log("PASS");
} catch (e) { console.log("FAIL: " + e.message); process.exit(1); }