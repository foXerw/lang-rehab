const assert = require("assert");
const { Cat } = require("./exercise.js");
try {
    assert.strictEqual(new Cat("W").speak(), "Meow");
    console.log("PASS");
} catch (e) { console.log("FAIL: " + e.message); process.exit(1); }