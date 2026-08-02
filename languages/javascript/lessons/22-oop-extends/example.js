class Cat extends Animal { speak() { return "Meow"; } }
module.exports = { Animal: require("./exercise.js").Animal, Cat };