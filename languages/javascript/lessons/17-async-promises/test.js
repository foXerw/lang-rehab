const assert = require("assert");
const { resolveValue } = require("./exercise.js");
(async () => {
    try {
        const result = resolveValue(42);
        assert.ok(result instanceof Promise);
        assert.strictEqual(await result, 42);
        console.log("PASS");
    } catch (e) { console.log("FAIL: " + e.message); process.exit(1); }
})();