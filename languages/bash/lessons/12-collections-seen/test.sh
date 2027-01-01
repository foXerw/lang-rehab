#!/usr/bin/env bash
set -eu
source "${BASH_SOURCE[0]%/*}/exercise.sh"

expect() {
    local expected=$1 actual
    shift
    actual=$("$@")
    if [[ "$actual" != "$expected" ]]; then
        printf 'expected %q, got %q\n' "$expected" "$actual" >&2
        exit 1
    fi
}

expect $'z\na\nA' unique_words z a z A
expect '' unique_words
expect $'00\n0' unique_words 00 0 00
printf 'PASS\n'
