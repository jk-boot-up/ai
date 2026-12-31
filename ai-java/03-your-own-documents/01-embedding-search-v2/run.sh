#!/usr/bin/env bash
# Runs the demo.
cd "$(dirname "$0")"
exec ../../gradlew -q --console=plain run
