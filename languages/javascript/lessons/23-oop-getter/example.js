class Temp {
    constructor(c) { this._c = c; }
    get fahrenheit() { return this._c * 9/5 + 32; }
}
module.exports = { Temp };