package main

import "fmt"

func check(ok bool, label string) {
	if !ok {
		panic(label)
	}
}

func main() {
	s := Stock{Left: 4}
	check(s.Take(2) && s.Left == 2, "take")
	check(!s.Take(3) && !s.Take(-1) && !s.Take(0) && s.Left == 2, "invalid")
	check(s.Take(2) && s.Left == 0, "last")
	fmt.Println("PASS")
}
