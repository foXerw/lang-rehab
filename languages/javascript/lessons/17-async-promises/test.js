const assert = require("assert");
const { resolveValue } = require("./exercise.js");
(async () => {
    try {
        assert.strictEqual(await resolveValue(42), 42);
        console.log("PASS");
    } catch (e) { console.log("FAIL: " + e.message); process.exit(1); }
})();