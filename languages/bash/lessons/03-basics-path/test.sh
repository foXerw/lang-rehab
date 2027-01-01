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

expect 'a b' leaf '/tmp/my dir/a b'
expect readme leaf readme
expect '' leaf 'tmp/'
expect '' leaf /
printf 'PASS\n'
