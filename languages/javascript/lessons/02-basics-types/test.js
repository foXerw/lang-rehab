const assert = require("assert");
const { typeOf } = require("./exercise.js");
try {
    assert.strictEqual(typeOf(42), "number");
    assert.strictEqual(typeOf("hi"), "string");
    assert.strictEqual(typeOf(true), "boolean");
    console.log("PASS");
} catch (e) { console.log("FAIL: " + e.message); process.exit(1); }