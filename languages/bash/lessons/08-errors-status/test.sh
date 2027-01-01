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

report() {
    if is_ok "$@"; then echo yes; else echo "$?"; fi
}
expect yes report ok
expect 1 report nope
expect 1 report
expect 1 report OK
printf 'PASS\n'
