package main

type Priced interface {
	Price() int
}

func total(items []Priced) int {
	sum := 0
	for _, item := range items {
		sum += item.Price()
	}
	return sum
}
