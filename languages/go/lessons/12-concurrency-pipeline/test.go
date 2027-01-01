package main

import "fmt"

func check(ok bool, label string) {
	if !ok {
		panic(label)
	}
}

func main() {
	in := make(chan int)
	out := double(in)
	go func() {
		in <- 3
		in <- -2
		close(in)
	}()
	check(<-out == 6 && <-out == -4, "order")
	_, ok := <-out
	check(!ok, "close")
	_, ok = <-double(in)
	check(!ok, "empty")
	fmt.Println("PASS")
}
