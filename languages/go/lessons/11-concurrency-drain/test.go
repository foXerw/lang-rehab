package main

import "fmt"

func check(ok bool, label string) {
	if !ok {
		panic(label)
	}
}

func main() {
	ch := make(chan int, 3)
	ch <- 4
	ch <- 0
	ch <- -1
	close(ch)
	check(sum(ch) == 3, "values")
	check(sum(ch) == 0, "closed")
	fmt.Println("PASS")
}
