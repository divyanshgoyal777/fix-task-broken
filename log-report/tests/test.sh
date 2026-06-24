#!/bin/bash

mkdir -p /logs/verifier

pytest /tests/test_outputs.py
RESULT=$?

if [ $RESULT -eq 0 ]; then
    echo 1 > /logs/verifier/reward.txt
else
    echo 0 > /logs/verifier/reward.txt
fi

# Minimal CTRF file
echo '{"results":{"tests":[]}}' > /logs/verifier/ctrf.json

exit 0