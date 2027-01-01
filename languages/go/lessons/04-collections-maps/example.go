package main

func duplicate(words []string) (string, bool) {
	seen := make(map[string]struct{})
	for _, word := range words {
		if _, ok := seen[word]; ok {
			return word, true
		}
		seen[word] = struct{}{}
	}
	return "", false
}
