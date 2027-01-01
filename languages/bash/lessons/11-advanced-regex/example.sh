#!/usr/bin/env bash

major() {
    if [[ $1 =~ ^v([0-9]+)[.]([0-9]+)$ ]]; then
        echo "${BASH_REMATCH[1]}"
    else
        echo invalid
    fi
}
