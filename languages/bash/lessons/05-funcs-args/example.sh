#!/usr/bin/env bash

emit() {
    local x
    for x in "$@"; do
        printf '>%s\n' "$x"
    done
}
