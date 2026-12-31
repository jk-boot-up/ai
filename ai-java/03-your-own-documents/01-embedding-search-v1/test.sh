#!/usr/bin/env bash
# Runs the tests.
cd "$(dirname "$0")"
exec ../../gradlew -q --console=plain test --rerun
