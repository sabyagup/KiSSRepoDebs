#!/bin/bash

set -e

echo "Setting up environment..."

python3.10 -m venv venv
source venv/bin/activate

pip install --upgrade pip
pip install -r requirements.txt

echo "Setup complete."