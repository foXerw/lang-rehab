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

expect $'[c]\n[]\n[a b]' reverse_args 'a b' '' c
expect '' reverse_args
expect '[*]' reverse_args '*'
printf 'PASS\n'
