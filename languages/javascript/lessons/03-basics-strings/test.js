const assert = require("assert");
const { reverseString } = require("./exercise.js");
try {
    assert.strictEqual(reverseString("hello"), "olleh");
    console.log("PASS");
} catch (e) { console.log("FAIL: " + e.message); process.exit(1); }