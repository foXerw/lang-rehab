const assert = require("assert");
const { isObject } = require("./exercise.js");
try {
    assert.strictEqual(isObject({}), true);
    assert.strictEqual(isObject(null), false);
    assert.strictEqual(isObject([]), false);
    console.log("PASS");
} catch (e) { console.log("FAIL: " + e.message); process.exit(1); }