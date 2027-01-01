#!/usr/bin/env bash

join_fields() {
    local IFS="$1"
    shift
    printf '%s\n' "$*"
}
