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

feed() { printf '%s' "$1" | prefix_lines; }
expect $': a \n:\n:b\\c' feed $' a \n\nb\\c'
expect '' feed ''
expect ':end' feed $'end\n'
printf 'PASS\n'
