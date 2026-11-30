#!/bin/bash
# Deploy alvira-site on Coolify (Hetzner brieflysites). Push to main first.
set -e
"$(dirname "$0")/coolify" POST "/deploy?uuid=mwxr2uqbycl9as6rjmb5fopk&force=false"
