const assert = require("assert");
const { isEven } = require("./exercise.js");
try {
    assert.strictEqual(isEven(4), true);
    assert.strictEqual(isEven(7), false);
    console.log("PASS");
} catch (e) { console.log("FAIL: " + e.message); process.exit(1); }