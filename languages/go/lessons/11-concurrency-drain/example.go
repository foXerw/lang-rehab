package main

func sum(in <-chan int) int {
	n := 0
	for value := range in {
		n += value
	}
	return n
}
