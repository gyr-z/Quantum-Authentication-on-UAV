# Quantum Authentication on UAV

**Deadline-Constrained Exclusive Corridor Admission for UAVs: Quantum Authorization and Recoverability-Aware Avionics**

**截止时间约束下的无人机排他性走廊准入：量子授权与可恢复性感知航电系统**

[![DOI](https://zenodo.org/badge/DOI/10.5281/zenodo.25489639.svg)](https://doi.org/10.5281/zenodo.25489639)
[![License: MIT](https://img.shields.io/badge/License-MIT-blue.svg)](LICENSE)

The code, archived experimental data, and LaTeX manuscript of our paper "[Deadline-Constrained Exclusive Corridor Admission for UAVs: Quantum Authorization and Recoverability-Aware Avionics](https://doi.org/10.5281/zenodo.25740351)" (Zenodo Preprint V2; concept DOI for all versions: [10.5281/zenodo.25489639](https://doi.org/10.5281/zenodo.25489639)).

To clone the repository, please run the following command:

```bash
git clone https://github.com/gyr-z/Quantum-Authentication-on-UAV.git --depth 1
cd Quantum-Authentication-on-UAV
```

If you use the code or data, please cite the following paper:

> Xie, S., Guo, Y., You, Y., & Zhang, Y. (2026). Deadline-Constrained Exclusive Corridor Admission for UAVs: Quantum Authorization and Recoverability-Aware Avionics. Zenodo. https://doi.org/10.5281/zenodo.25740351

```bibtex
@misc{xie2026deadline,
  author       = {Xie, Sicheng and Guo, Yuanrui and You, Yiming and Zhang, Yuqi},
  title        = {Deadline-Constrained Exclusive Corridor Admission for UAVs: Quantum Authorization and Recoverability-Aware Avionics},
  year         = {2026},
  publisher    = {Zenodo},
  doi          = {10.5281/zenodo.25740351},
  url          = {https://doi.org/10.5281/zenodo.25740351}
}
```

## Quick Links

+ [Overview](#overview)
+ [v2.3 Submission Revision](#v23-submission-revision)
+ [Requirements](#requirements)
+ [Data Preparation](#data-preparation)
+ [Experiments](#experiments)
  + [Main Results](#main-results)
  + [Reproduce Results](#reproduce-results)
+ [Repository Structure](#repository-structure)
+ [License](#license)

## Overview

<p align="center">
  <img src="figs/fig1_overview.png" width="88%" alt="System architecture overview (Fig. 1)">
</p>

An unmanned aerial vehicle (UAV) approaching a controlled corridor may have to commit to braking before two air-traffic service providers can reconcile a reservation. This study couples ground-based BB84 quantum authorization with a classical, IMA-partitioned flight controller, separating duplicate provider starts from physical corridor entry. Copy resistance is enforced strictly on the ground—the aircraft requires no quantum hardware—while the protected flight-control computer (FCC) independently monitors stopping clearance every 50 ms, persists revocation epochs, and verifies directional entry-region containment before commitment.

飞机在必须制动前，还能等待两家服务商协调多久？本研究将地面 BB84 量子授权与经典分区航电飞控相结合，严格区分服务域重复启动与飞机实际进入走廊两类事件；无人机无需机载量子硬件，仅通过空地链路接收经典签名证明，并由受保护飞控独立完成安全制动监测、持久撤权与几何包络核验。

You can find the latest preprint on [Zenodo (V2)](https://doi.org/10.5281/zenodo.25740351) (all versions: [10.5281/zenodo.25489639](https://doi.org/10.5281/zenodo.25489639)), open the latest [v2.3 submission PDF](submissions/v2.3/manuscript/v2.3/Draf-v2.3.pdf), or compile the earlier baseline manuscript [manuscript/Draf.tex](manuscript/Draf.tex) directly.

## v2.3 Submission Revision

[Paper and supplement (v2.3 PDF)](submissions/v2.3/manuscript/v2.3/Draf-v2.3.pdf) · [Anonymous PDF](submissions/v2.3/manuscript/v2.3/Draf-v2.3-anonymous.pdf) · [LaTeX source](submissions/v2.3/manuscript/v2.3/Draf-v2.3.tex) · [Revision notes](submissions/v2.3/manuscript/v2.3/REVISION-v2.3.md) · [Reproduction guide](submissions/v2.3/README.md)

The isolated `submissions/v2.3/` directory preserves the complete v2.3 submission manuscript, 120 m nonlinear 6-DoF tailwind flight evaluation, noisy BB84 bounds ($\varepsilon = 10^{-7}$, 2,048-qubit Profile 1 and 384-qubit complementary token, $>80.99\%$ entry lower bound), and SHA-256 verified replay pipeline. Run the v2.3 verification from `submissions/v2.3` in a Python 3.12 virtual environment:

`submissions/v2.3/` 独立目录完整归档了 v2.3 投稿修订版论文、120 m 顺风 6-DoF 非线性飞行评估、高噪声量子边界与完整复现脚本。请在 Python 3.12 虚拟环境中进入该目录运行校验（下方的 Main Results 与 `scripts/` 保留早期预印本基线工作流）：

```bash
cd submissions/v2.3
shasum -a 256 -c manuscript/v2.3/REPLAY.sha256
python -m pip install -r quantum_avionics/reproduce/requirements.txt
python -B manuscript/v2.3/reproduce.py
```

## Requirements

The Python verification and replay pipeline is tested with **Python 3.12**. The pinned package versions are listed in [requirements.txt](requirements.txt) (mirrored in [quantum_avionics/reproduce/requirements.txt](quantum_avionics/reproduce/requirements.txt)):

+ `numpy==2.4.6`
+ `scipy==1.15.3`
+ `matplotlib==3.11.1`
+ `cbor2==5.6.5`
+ `cryptography==44.0.3`

To set up the environment from the repository root, create and activate a virtual environment and run:

```bash
python -m pip install -r requirements.txt
```

Optional tools for standalone components:
+ **MATLAB**: required only to run the separate 1D predictive command-governor experiment (`matlab/run_geofence_1d.m`, Section S12).
+ **LaTeX (`pdflatex` with `IEEEtran`)**: required only to rebuild the PDF from `manuscript/Draf.tex`.

No quantum backend or physical flight hardware is required to reproduce the paper's software, numerical, and signed-interface results.

## Data Preparation

All archived experimental datasets, frozen signed-trajectory fixtures, and expected reference outputs are already included in the repository—**no external dataset download is needed**:

+ `quantum_avionics/supplementary/data/`: archived quantum, network, scheduling, and flight evaluation datasets.
+ `quantum_avionics/reproduce/frozen/`: frozen nominal grid trajectories, timing probes, and model outputs.
+ `quantum_avionics/reproduce/expected_results/`: reference stdout and CSV baselines checked by `verify_replays.py` (relative tolerance `1e-9`, absolute tolerance `1e-15`).

Signed integration tests use ephemeral Ed25519 keys and temporary SQLite journals automatically created at runtime.

## Experiments

### Main Results

<p align="center">
  <img src="figs/fig2_delay_map.png" width="82%" alt="Entry probability difference heatmap at 120 m (Fig. 2)">
</p>

| Scenario / 场景 | Result / 结果 |
| --- | --- |
| Providers isolated through the last useful start, 1% duplicate budget (120 m binary reference) / 在最后有效启动时刻前持续断联，双启动预算 1%（120 米基准） | Lower of two entry rates: classical ceiling **19.81%**, 33-qubit complementary token lower bound **32.90%** (simulated **33.22%**), 64-qubit reference **30.88%** / 经典上界 19.81%，33 比特互补票据下界 32.90%（64 比特基准 30.88%） |
| Signed release after 1 s of propagation, 120 m approach / 签名释放传播 1 秒，初距 120 米 | Simulated gain over randomized priority: **+2.3285 pp** for the 33-qubit token (**+0.2645 pp** for the 64-qubit reference) / 相对随机优先的模拟增益：33 比特 +2.3285 个百分点（64 比特 +0.2645 个百分点） |
| 3 m/s coasting wait under isolation, 1% duplicate budget (Section S12) / 断联下 3 m/s 滑行等待，双启动预算 1%（S12） | Classical ceiling **40.50%**, 33-qubit lower bound **68.66%**, 64-qubit reference **64.44%** / 经典上界 40.50%，33 比特下界 68.66%（64 比特 64.44%） |
| Nominal flight grid (1,152 signed cases) / 名义飞行网格（1,152 组工况） | State-driven gate **417** vs. best zero-reach fixed gate (5.25 s) **216** admissions with **zero** unauthorized reaches / 均无未授权触界，状态门准入 417 次，最佳固定门 216 次 |

*Scope note*: The bounds assume identical approaches, the stated waiting policy, and the paper's transport model. Evidence consists of mathematical proofs, paired simulation, and signed software tests; flight trials and physical quantum memories remain untested.

### Reproduce Results

All reproduction scripts live in `scripts/` (wrapping the underlying modules in `quantum_avionics/reproduce/`). Run them from the repository root:

#### 1. Full Verification Suite & Unit Tests (Recommended)

```bash
bash scripts/verify_all.sh
```

Or run directly with Python (Linux / macOS / Windows PowerShell):

```bash
python -B quantum_avionics/reproduce/verify_replays.py
make -C quantum_avionics test PYTHON=python
```

#### 2. 33-Qubit Complementary BB84 Admission (Section VI-A & S11)

```bash
bash scripts/run_complementary.sh
```

#### 3. Section S12 Coasting / Paced Approach (3 m/s Wait Policy)

```bash
bash scripts/run_paced_approach.sh
```

#### 4. Sections VI-A–VI-D & S11 Numerical Replays (Bounds, Delay Map, Threshold Profiles)

```bash
bash scripts/run_numerical_replay.sh
```

#### 5. Sections VI-D, VI-E & S7 Signed Integration & Restart Revocation Tests

```bash
bash scripts/run_signed_integration.sh
```

#### 6. Sections S3, S12 & S13 Model Extensions (Random Loading, Continuous Approach, Multi-Provider Ceilings)

```bash
bash scripts/run_extensions.sh
```

#### 7. Standalone 1D Predictive Command Governor (Section S12, MATLAB)

Open MATLAB at the repository root and run:

```matlab
run_geofence_1d
```

See [matlab/README.md](matlab/README.md) for parameter details (`12 m` boundary, `0.1 s` step, outputs written to `matlab/results/`).

#### 8. Build the Manuscript PDF

```bash
cd manuscript
pdflatex -halt-on-error Draf.tex
pdflatex -halt-on-error Draf.tex
```

For detailed per-script documentation, see [quantum_avionics/reproduce/README.md](quantum_avionics/reproduce/README.md) and [quantum_avionics/README.md](quantum_avionics/README.md).

## Repository Structure

```text
Quantum-Authentication-on-UAV/
├── figs/                          # Overview and main result figures (Fig. 1 & Fig. 2 PNGs, vector PDFs, TikZ sources & generator)
├── submissions/v2.3/              # Isolated v2.3 submission revision (Draf-v2.3.tex/pdf, 6-DoF flight eval, REPLAY.sha256)
├── scripts/                       # One-command reproduction entrypoints for baseline workflow (Bash wrappers)
├── manuscript/                    # Earlier baseline IEEE T-ASE LaTeX source (Draf.tex), IEEEtran.cls, build guide
├── matlab/                        # Standalone 1D predictive command-governor experiment (Section S12)
├── quantum_avionics/              # Core Python implementation, frozen/archived data, proofs & tests
│   ├── reproduce/                 # Verification suite, replay scripts, expected_results/, frozen/
│   ├── supplementary/data/        # Archived quantum, network, and mission datasets
│   ├── evidence/                  # Technical notes (paced_approach.md, complementary_domains.tex, reports)
│   ├── figures/                   # Standalone TikZ figure sources
│   └── Makefile                   # Make targets for verification, tests, and figure generation
├── run_geofence_1d.m              # Root MATLAB launcher forwarding to matlab/run_geofence_1d.m
├── requirements.txt               # Pinned Python 3.12 dependencies
├── LICENSE                        # MIT License
└── README.md                      # Project overview, citation, and reproduction guide
```

## License

This project is released under the [MIT License](LICENSE).
