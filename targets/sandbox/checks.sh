#!/usr/bin/env bash
set -euo pipefail
# Reports for the gate. The JUnit file name is the level (round-N/checks.junit.xml); the LCOV feeds the diff-coverage check.
# Coverage is a command-line flag: Node refuses it in NODE_OPTIONS.
if [[ -n "${FACTORY_JUNIT_DIR:-}" ]]; then
  args=(--test-reporter=spec --test-reporter-destination=stdout --test-reporter=junit "--test-reporter-destination=$FACTORY_JUNIT_DIR/unit.xml")
  if [[ -n "${FACTORY_COVERAGE_DIR:-}" ]]; then
    args+=(--experimental-test-coverage --test-reporter=lcov "--test-reporter-destination=$FACTORY_COVERAGE_DIR/lcov.info")
  fi
  npm test -- "${args[@]}"
else
  npm test
fi
