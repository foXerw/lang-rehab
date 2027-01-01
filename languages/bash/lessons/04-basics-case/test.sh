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

expect shell classify 'a b.sh'
expect shell classify .bash
expect python classify m.py
expect other classify x.py.bak
expect other classify M.PY
printf 'PASS\n'
