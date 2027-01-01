package main

type Stock struct {
	Left int
}

func (s *Stock) Take(n int) bool {
	if n <= 0 || n > s.Left {
		return false
	}
	s.Left -= n
	return true
}
