const assert = require("assert");
const { getValue } = require("./exercise.js");
try {
    assert.strictEqual(getValue({a:1,b:2}, "a"), 1);
    assert.strictEqual(getValue({}, "x"), undefined);
    console.log("PASS");
} catch (e) { console.log("FAIL: " + e.message); process.exit(1); }