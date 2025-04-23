#!/usr/bin/env bash
set -euo pipefail

# Helper to export dates and make a tiny change (append newline) to force a commit.

if [[ $# -lt 1 ]]; then
  echo "usage: $0 ISO-8601" >&2
  exit 1
fi

export GIT_AUTHOR_DATE="$1"
export GIT_COMMITTER_DATE="$1"

echo "# tick $(date +%s)" >> .commit_log

