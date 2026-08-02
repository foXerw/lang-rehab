const assert = require("assert");
const { fizzbuzz } = require("./exercise.js");
try {
    assert.strictEqual(fizzbuzz(3), "Fizz");
    assert.strictEqual(fizzbuzz(5), "Buzz");
    assert.strictEqual(fizzbuzz(15), "FizzBuzz");
    assert.strictEqual(fizzbuzz(1), "1");
    console.log("PASS");
} catch (e) { console.log("FAIL: " + e.message); process.exit(1); }