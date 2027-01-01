package main

import "fmt"

func check(ok bool, label string) {
	if !ok {
		panic(label)
	}
}

func main() {
	for _, want := range []bool{false, true} {
		trace := ""
		got := run(func() bool { trace += "W"; return want },
			func() { trace += "A" }, func() { trace += "B" })
		check(got == want && trace == "WBA", "cleanup")
	}
	fmt.Println("PASS")
}
