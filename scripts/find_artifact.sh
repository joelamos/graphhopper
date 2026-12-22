#!/usr/bin/env bash
# Print the id of the newest run that still has the artifact, so that extracts are downloaded from Geofabrik only once.
set -euo pipefail
gh api "repos/$GITHUB_REPOSITORY/actions/artifacts?name=$1&per_page=100" \
  --jq '[.artifacts[] | select(.expired | not)] | sort_by(.created_at) | last | .workflow_run.id // empty'
