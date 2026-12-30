function divide(a, b) {
    // Number 除零不会自动抛出异常，需显式检查。
    if (b === 0) throw new RangeError("denominator is zero");
    return a / b;
}

function safeDivide(a, b) {
    try {
        return divide(a, b);
    } catch (error) {
        if (error instanceof RangeError) return null;
        throw error;
    }
}
module.exports = { safeDivide };
