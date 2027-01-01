package main

import "fmt"

func check(ok bool, label string) {
	if !ok {
		panic(label)
	}
}

func main() {
	x, ok := duplicate([]string{"a", "b", "b", "a"})
	check(ok && x == "b", "order")
	x, ok = duplicate([]string{"", ""})
	check(ok && x == "", "empty key")
	x, ok = duplicate(nil)
	check(!ok && x == "", "nil")
	fmt.Println("PASS")
}
