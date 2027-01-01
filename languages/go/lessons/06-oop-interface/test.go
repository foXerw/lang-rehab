package main

import "fmt"

func check(ok bool, label string) {
	if !ok {
		panic(label)
	}
}

type Fee int

func (f Fee) Price() int { return int(f) }

type Pair struct{ a, b int }

func (p Pair) Price() int { return p.a + p.b }

func main() {
	check(total([]Priced{Fee(4), Pair{2, 3}}) == 9, "mixed")
	check(total(nil) == 0, "empty")
	fmt.Println("PASS")
}
