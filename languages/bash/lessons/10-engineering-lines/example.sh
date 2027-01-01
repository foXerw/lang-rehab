#!/usr/bin/env bash

prefix_lines() {
    local line
    while IFS= read -r line || [[ -n "$line" ]]; do
        printf ':%s\n' "$line"
    done
}
