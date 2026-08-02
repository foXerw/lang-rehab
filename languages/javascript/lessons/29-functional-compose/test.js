const assert = require("assert");
const { compose } = require("./exercise.js");
try {
    const f = compose(x => x + 1, x => x * 2);
    assert.strictEqual(f(5), 11);
    console.log("PASS");
} catch (e) { console.log("FAIL: " + e.message); process.exit(1); }