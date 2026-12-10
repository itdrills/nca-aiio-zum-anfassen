# NCA-AIIO hands-on – companion repository

Files for the course **NCA-AIIO hands-on** (German: *NCA-AIIO zum Anfassen*), a hands-on preparation for
the **NVIDIA-Certified Associate: AI Infrastructure and Operations (NCA-AIIO)** exam.

- Course (English): https://itdrills.com
- Course (German): https://itdrills.de

The course needs no GPU. It runs on two Ubuntu 24.04 VMs and practises every exam domain with real
tools: measuring CPU, memory and network, working out power, cooling and memory sizing from data
sheets, RDMA with Soft-RoCE, a BMC emulator with Redfish and IPMI, Slurm with GPUs as generic
resources, and Kubernetes with NVIDIA's GPU Operator and DCGM exporter on simulated GPUs
(NVIDIA `nvml-mock`). What cannot be built in a lab is marked as "concept only" in the course and
practised with calculations and exam-style questions.

This course is not affiliated with NVIDIA and contains no official exam material.

## Layout

Files are sorted by the machine they belong on, then by day. The repository grows with the course;
it only contains files that a published day actually uses.

| Folder | Day | Topic |
|---|---|---|
| `laptop/tag00` | 0 | `ssh-config`: short names `aiio1` and `aiio2` for your own `~/.ssh/config` |
| `aiio1/tag00`, `aiio2/tag00` | 0 | `hosts`: the lab's `/etc/hosts`; `hosts.debian.tmpl`: the cloud-init template that keeps it after a reboot |
| `aiio1/tag01` | 1 | uv project `bestellzettel` (`pyproject.toml`, `uv.lock`: scikit-learn 1.10.0, NumPy 2.5.5) and five small programs on the scikit-learn digits data set: `zettel.py` (an image as a table of numbers), `regel.py` (a hand-written rule), `lernen.py` (decision tree, training vs. test accuracy), `netz.py` (small neural network, loss per epoch), `matmul.py` (CPU matrix multiplication in GFLOP/s) |
| `aiio1/tag02` | 2 | uv project `rezeptbuch` (`pyproject.toml`, `uv.lock`: scikit-learn 1.9.1, NumPy 2.5.5, skl2onnx 1.20.0, ONNX Runtime 1.32.0) and eight programs on training vs. inference: `rezept.py` (train a two-layer network, save a checkpoint), `inhalt.py` (what a checkpoint contains: weights plus Adam optimizer state), `backen.py` (inference with scikit-learn), `export.py` (export to ONNX, FP32), `filiale.py` (inference with ONNX Runtime: latency, throughput, accuracy per batch size), `waage.py` (FP64/FP32/BF16/FP16/FP8 compared), `quant.py` (dynamic INT8 quantization), `drift.py` (shifted test images to show data drift) |
| `aiio1/tag03` | 3 | NVIDIA software stack without a GPU: `ofen.cu` (a tiny CUDA program that prints the CUDA runtime version, the driver's CUDA version and the GPU count or the CUDA error; build it inside `nvcr.io/nvidia/cuda:13.5.1-devel-ubuntu24.04` with `nvcc -o ofen ofen.cu`), `nvidia-container-toolkit.list` (apt source for the NVIDIA Container Toolkit with `signed-by`, goes to `/etc/apt/sources.list.d/`) |

The course text explains every file step by step; the files are not meant as a ready-made setup. You
create and edit them yourself with `nano`, and this repository is there to compare. Comments and names
are in German, as in the course. Addresses (`172.16.0.x`) are examples – replace them with your own.
No keys, tokens or passwords are included.

## Versions (checked 2026-12-09)

Ubuntu 24.04.5 · Docker 29.1.3 (`docker.io`) · kind v0.33.0 · kubectl v1.37.4 · Helm v4.3.3 ·
crane 0.22.1 · uv 0.13.13 · Python 3.12.3

Day 1 (checked 2026-12-10): scikit-learn 1.10.0 · NumPy 2.5.5 (SciPy 1.18.1). Run the programs inside
`aiio1/tag01` with `uv run python <file> [argument]`; `uv sync` recreates the exact environment from `uv.lock`.

Day 2 (checked 2026-12-10): scikit-learn 1.9.1 · NumPy 2.5.5 · skl2onnx 1.20.0 · ONNX Runtime 1.32.0 (onnx 1.23.2,
ml-dtypes 0.7.0). scikit-learn 1.10.0 is deliberately not used: skl2onnx 1.20.0 fails to import with it
(`ImportError: cannot import name 'PassiveAggressiveClassifier'`). Run the programs inside `aiio1/tag02`,
starting with `uv run python rezept.py 1024`, which also writes `pruefzettel.npz` for the other programs.

Day 3 (checked 2026-12-10): CUDA images `nvcr.io/nvidia/cuda:13.5.1-base-ubuntu24.04` and `-devel-ubuntu24.04`
(nvcc 13.5.79) · NVIDIA Container Toolkit 1.20.2-1 · optional NGC CLI 5.2.0. Without a GPU, `ofen` reports CUDA
error 35 (`cudaErrorInsufficientDriver`, no driver) or, with the image's `cuda-compat` libraries on
`LD_LIBRARY_PATH`, error 100 (`cudaErrorNoDevice`). That is the expected result in this lab.

## License

MIT, except `*/tag00/hosts.debian.tmpl`: it is a modified copy of the cloud-init template
`hosts.debian.tmpl` and keeps cloud-init's dual license (Apache-2.0 or GPL-3.0).
