package main

import "fmt"

func check(ok bool, label string) {
	if !ok {
		panic(label)
	}
}

func main() {
	xs := []int{1, -2, 0, 3}
	ys := positives(xs)
	check(len(ys) == 2 && ys[0] == 1 && ys[1] == 3, "filter")
	ys[0] = 9
	check(xs[0] == 1 && xs[1] == -2, "alias")
	check(len(positives(nil)) == 0, "nil")
	fmt.Println("PASS")
}
