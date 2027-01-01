package main

func run(work func() bool, closeA, closeB func()) bool {
	defer closeA()
	defer closeB()
	return work()
}
