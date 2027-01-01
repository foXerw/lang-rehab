package main

import "fmt"

func check(ok bool, label string) {
	if !ok {
		panic(label)
	}
}

func main() {
	n, err := parse("-17")
	check(n == -17 && err == nil, "integer")
	for _, s := range []string{"", "2x", "99999999999999999999999"} {
		n, err = parse(s)
		check(n == 0 && err != nil, "bad input")
	}
	fmt.Println("PASS")
}
