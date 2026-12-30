class Animal {
    constructor(name) { this.name = name; }
    speak() { return "..."; }
}
class Cat extends Animal {
    speak() { return "Meow"; }
}
module.exports = { Animal, Cat };
