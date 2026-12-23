#!/usr/bin/env bash
# This script runs the full reproducibility verification suite and unit tests.
# Authors: Sicheng Xie, Yuanrui Guo, Yiming You, Yuqi Zhang
# Date: 2026-12
# Copyright (c) 2026 Sicheng Xie, Yuanrui Guo, Yiming You, and Yuqi Zhang.
# See LICENSE file in the project root for license information.

set -euo pipefail

SCRIPT_DIR="$(cd "$(dirname "${BASH_SOURCE[0]}")" && pwd)"
REPO_ROOT="$(cd "${SCRIPT_DIR}/.." && pwd)"
PYTHON_BIN="${PYTHON:-python3}"

if ! command -v "${PYTHON_BIN}" >/dev/null 2>&1; then
  PYTHON_BIN="python"
fi

echo "[1/2] Running end-to-end replay verification..."
"${PYTHON_BIN}" -B "${REPO_ROOT}/quantum_avionics/reproduce/verify_replays.py"

echo "[2/2] Running unit and regression tests..."
(
  cd "${REPO_ROOT}/quantum_avionics"
  "${PYTHON_BIN}" -B -m unittest reproduce/test_extended.py
  PYTHONPATH=reproduce "${PYTHON_BIN}" -B -m unittest \
    uav_joint_assurance_20261028.test_joint \
    uav_tase_manuscript_20261028.analysis.test_gate_comparison \
    uav_tase_manuscript_20261028.analysis.test_gate_pareto
)

echo "All verification checks and unit tests passed."
