#!/bin/bash

set -e

MODE=$1

# Activate virtual environment
if [ -d "venv" ]; then
    source venv/bin/activate
else
    echo "Virtual environment not found. Run setup.sh first."
    exit 1
fi

echo "Checking trace file..."

TRACE_FILE="GenData/huawei2023.pckl"

if [ ! -f "$TRACE_FILE" ]; then
    echo "Trace file not found. Generating..."
    python3 split/gen/gen_huawei2023_trace.py
else
    echo "Trace file already exists."
fi

echo "Starting artifact run..."

if [ "$MODE" == "--quick" ]; then
    echo "Running quick test (recommended for reviewers)..."
    
    # Call your existing script
    bash run_sim.sh

elif [ "$MODE" == "--full" ]; then
    echo "Running full experiment..."
    
    bash run_sim.sh

else
    echo "Usage:"
    echo "  bash run.sh --quick"
    echo "  bash run.sh --full"
    exit 1
fi

echo "Run completed successfully."