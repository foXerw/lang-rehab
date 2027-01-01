#!/usr/bin/env bash

reverse_args() {
    local items=("$@") i
    for ((i=${#items[@]}-1; i>=0; --i)); do
        printf '[%s]\n' "${items[i]}"
    done
}
