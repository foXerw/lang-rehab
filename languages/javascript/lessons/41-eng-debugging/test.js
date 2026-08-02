const assert = require("assert");
const { describe } = require("./exercise.js");
try {
    assert.strictEqual(describe([1,2]), "array");
    assert.strictEqual(describe("x"), "string");
    console.log("PASS");
} catch (e) { console.log("FAIL: " + e.message); process.exit(1); }