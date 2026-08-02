const assert = require("assert");
const { greet } = require("./exercise.js");
try {
    assert.strictEqual(greet("Ada"), "Hello, Ada!");
    assert.strictEqual(greet("World"), "Hello, World!");
    console.log("PASS");
} catch (e) { console.log("FAIL: " + e.message); process.exit(1); }