#!/usr/bin/env bash

classify() {
    case "$1" in
        *.sh|*.bash) echo shell ;;
        *.py) echo python ;;
        *) echo other ;;
    esac
}
