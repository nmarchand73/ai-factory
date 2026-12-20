#!/usr/bin/env bash
set -euo pipefail
# Per-test report for the gate (round-N/checks.junit.xml).
if [[ -n "${FACTORY_JUNIT_DIR:-}" ]]; then
  export NODE_OPTIONS="--test-reporter=spec --test-reporter-destination=stdout --test-reporter=junit --test-reporter-destination=$FACTORY_JUNIT_DIR/unit.xml"
fi
npm test
