#!/usr/bin/env bash

sum_ints() {
    local n total=0
    for n in "$@"; do
        total=$((total + n))
    done
    printf '%s\n' "$total"
}
