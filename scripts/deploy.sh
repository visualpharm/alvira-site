#!/bin/bash
# Deploy alvira-site on Coolify (Hetzner brieflysites). Push to main first.
set -e
"$(dirname "$0")/coolify" GET "/deploy?uuid=${ALVIRA_APP_UUID:-APP_UUID}&force=false"
