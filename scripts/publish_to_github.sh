#!/usr/bin/env bash
set -euo pipefail

if [ "$#" -ne 1 ]; then
  echo "Usage: scripts/publish_to_github.sh <git-remote-url>"
  echo
  echo "Example:"
  echo "  scripts/publish_to_github.sh git@github.com:YOUR_NAME/relaytrust.git"
  exit 64
fi

remote_url="$1"

if ! git rev-parse --is-inside-work-tree >/dev/null 2>&1; then
  echo "Error: run this from inside the RelayTrust git repository."
  exit 1
fi

if [ -n "$(git status --porcelain)" ]; then
  echo "Error: working tree is not clean. Commit or stash changes before publishing."
  git status --short
  exit 1
fi

current_branch="$(git branch --show-current)"
if [ "$current_branch" != "main" ]; then
  echo "Error: expected to publish from main, currently on $current_branch."
  exit 1
fi

if git remote get-url origin >/dev/null 2>&1; then
  existing_url="$(git remote get-url origin)"
  if [ "$existing_url" != "$remote_url" ]; then
    echo "Error: origin already points to $existing_url"
    echo "Refusing to replace it automatically."
    exit 1
  fi
else
  git remote add origin "$remote_url"
fi

git push -u origin main
