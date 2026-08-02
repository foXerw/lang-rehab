const assert = require("assert");
const { strictEqual } = require("./exercise.js");
try {
    assert.strictEqual(strictEqual(1, 1), true);
    assert.strictEqual(strictEqual(1, "1"), false);
    console.log("PASS");
} catch (e) { console.log("FAIL: " + e.message); process.exit(1); }