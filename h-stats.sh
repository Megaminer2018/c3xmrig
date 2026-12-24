#!/usr/bin/env bash
c3_read_stats() {
    local result
    khs=0
    stats=null
    if result=$(python3 -IB "$(dirname -- "${BASH_SOURCE[0]}")/integration.py" stats); then
        IFS=$'\t' read -r khs stats <<< "$result"
    fi
}
c3_read_stats
