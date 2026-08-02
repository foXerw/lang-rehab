const assert = require("assert");
const { Dog } = require("./exercise.js");
try {
    assert.strictEqual(new Dog("Rex").bark(), "Rex says Woof!");
    console.log("PASS");
} catch (e) { console.log("FAIL: " + e.message); process.exit(1); }