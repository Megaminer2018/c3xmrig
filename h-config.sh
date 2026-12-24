#!/usr/bin/env bash
c3_write_config() {
    local dir
    dir=$(cd -- "$(dirname -- "${BASH_SOURCE[0]}")" && pwd) || return 1
    CUSTOM_URL="${CUSTOM_URL:-}" CUSTOM_TEMPLATE="${CUSTOM_TEMPLATE:-}" \
    CUSTOM_PASS="${CUSTOM_PASS:-x}" CUSTOM_ALGO="${CUSTOM_ALGO:-rx/0}" \
    CUSTOM_USER_CONFIG="${CUSTOM_USER_CONFIG:-}" CUSTOM_API_PORT="${CUSTOM_API_PORT:-18067}" \
        python3 -IB "$dir/integration.py" config
}
c3_write_config
