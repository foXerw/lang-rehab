const assert = require("assert");
const { fileExists } = require("./exercise.js");
try {
    assert.strictEqual(fileExists("/nonexistent"), false);
    console.log("PASS");
} catch (e) { console.log("FAIL: " + e.message); process.exit(1); }