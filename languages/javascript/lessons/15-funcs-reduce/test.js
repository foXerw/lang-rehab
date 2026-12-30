const assert = require("assert");
const { maxOf } = require("./exercise.js");
try {
    assert.strictEqual(maxOf([3,1,5,2]), 5);
    assert.strictEqual(maxOf([-4, -2]), -2);
    console.log("PASS");
} catch (e) { console.log("FAIL: " + e.message); process.exit(1); }