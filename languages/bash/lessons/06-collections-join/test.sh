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

expect 'a b,,c,' join_fields , 'a b' '' c ''
expect '' join_fields :
expect 'a:b' join_fields : a b
printf 'PASS\n'
