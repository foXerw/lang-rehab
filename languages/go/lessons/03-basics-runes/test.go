package main

import "fmt"

func check(ok bool, label string) {
	if !ok {
		panic(label)
	}
}

func main() {
	check(countRune("猫a猫", '猫') == 2, "unicode")
	check(countRune("", 'a') == 0, "empty")
	check(countRune("abc", 'x') == 0, "absent")
	fmt.Println("PASS")
}
