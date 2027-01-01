package main

import "fmt"

func check(ok bool, label string) {
	if !ok {
		panic(label)
	}
}

func main() {
	n, ok := divide(-7, 2)
	check(ok && n == -3, "negative")
	n, ok = divide(1, 0)
	check(!ok && n == 0, "zero divisor")
	n, ok = divide(1, 2)
	check(ok && n == 0, "zero quotient")
	fmt.Println("PASS")
}
