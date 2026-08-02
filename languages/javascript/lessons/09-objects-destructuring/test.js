const assert = require("assert");
const { swap } = require("./exercise.js");
try {
    assert.deepStrictEqual(swap([1, 2]), [2, 1]);
    console.log("PASS");
} catch (e) { console.log("FAIL: " + e.message); process.exit(1); }