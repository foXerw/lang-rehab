const assert = require("assert");
const { Temp } = require("./exercise.js");
try {
    assert.strictEqual(new Temp(0).fahrenheit, 32);
    console.log("PASS");
} catch (e) { console.log("FAIL: " + e.message); process.exit(1); }