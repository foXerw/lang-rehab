const assert = require("assert");
const { parseJSON } = require("./exercise.js");
try {
    assert.strictEqual(parseJSON("42"), 42);
    assert.deepStrictEqual(parseJSON('{"a":1}'), {a:1});
    console.log("PASS");
} catch (e) { console.log("FAIL: " + e.message); process.exit(1); }