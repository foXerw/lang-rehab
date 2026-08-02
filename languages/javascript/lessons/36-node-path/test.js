const assert = require("assert");
const { getExt } = require("./exercise.js");
try {
    assert.strictEqual(getExt("a.txt"), ".txt");
    assert.strictEqual(getExt("a"), "");
    console.log("PASS");
} catch (e) { console.log("FAIL: " + e.message); process.exit(1); }