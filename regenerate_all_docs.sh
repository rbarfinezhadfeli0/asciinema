#!/bin/bash
# Regenerate all documentation
set -e

echo "===================================="
echo "Regenerating All Documentation"
echo "===================================="
echo

echo "Step 1: Per-file documentation..."
python3 generate_docs.py

echo
echo "Step 2: Per-folder documentation..."
python3 generate_folder_docs.py

echo
echo "Step 3: Complete remaining folders..."
python3 complete_folder_docs.py

echo
echo "Step 4: Global documentation..."
python3 generate_global_docs.py

echo
echo "Step 5: Verification and README..."
python3 generate_verification.py

echo
echo "===================================="
echo "✓ All documentation regenerated!"
echo "===================================="
