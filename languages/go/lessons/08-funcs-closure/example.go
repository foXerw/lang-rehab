package main

func counter(start int) func(int) int {
	return func(delta int) int {
		start += delta
		return start
	}
}
