package main

import "fmt"

func check(ok bool, label string) {
	if !ok {
		panic(label)
	}
}

func main() {
	check(index([]string{"a", "b", "b"}, "b") == 1, "first")
	check(index([]int{0, 1}, 0) == 0, "zero")
	check(index([]int(nil), 4) == -1, "nil")
	fmt.Println("PASS")
}
