package main

import "fmt"

func check(ok bool, label string) {
	if !ok {
		panic(label)
	}
}

func main() {
	a, b := counter(1), counter(1)
	check(a(2) == 3 && a(-1) == 2, "state")
	check(b(0) == 1, "independent")
	fmt.Println("PASS")
}
