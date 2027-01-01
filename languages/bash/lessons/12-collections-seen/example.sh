#!/usr/bin/env bash

unique_words() {
    local -A seen=()
    local word
    for word in "$@"; do
        if [[ -z "${seen[$word]-}" ]]; then
            seen[$word]=1
            printf '%s\n' "$word"
        fi
    done
}
