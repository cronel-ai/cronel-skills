#!/bin/sh
# Prints a short overview of a git repository. It reads only the names of the tracked files.
set -eu
cd "${1:-.}"

files=$(git ls-files)

echo "Files: $(printf '%s\n' "$files" | wc -l | tr -d ' ')"

echo
echo "Largest folders:"
printf '%s\n' "$files" | awk -F/ 'NF > 1 { print (NF > 2 ? $1 "/" $2 : $1) }' |
  sort | uniq -c | sort -rn | head -n 20

echo
echo "File types:"
printf '%s\n' "$files" | awk -F/ '{ print $NF }' | awk -F. 'NF > 1 { print $NF }' |
  sort | uniq -c | sort -rn | head -n 12

echo
echo "Guides and build files:"
printf '%s\n' "$files" |
  grep -E '(^|/)(AGENTS\.md|CLAUDE\.md|README\.md|Makefile|package\.json|Cargo\.toml|pyproject\.toml|go\.mod|Package\.swift|pom\.xml|build\.gradle(\.kts)?|Gemfile|composer\.json)$' |
  awk -F/ '{ print NF, $0 }' | sort -n | cut -d' ' -f2- | head -n 15 || true
