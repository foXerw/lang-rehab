const assert = require("assert");
const { sumArray } = require("./exercise.js");
try {
    assert.strictEqual(sumArray([1,2,3]), 6);
    assert.strictEqual(sumArray([]), 0);
    console.log("PASS");
} catch (e) { console.log("FAIL: " + e.message); process.exit(1); }