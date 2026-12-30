const assert = require("assert");
const { fileExists } = require("./exercise.js");
try {
    assert.strictEqual(fileExists(__filename), true);
    assert.strictEqual(fileExists(__filename + ".missing"), false);
    console.log("PASS");
} catch (e) { console.log("FAIL: " + e.message); process.exit(1); }