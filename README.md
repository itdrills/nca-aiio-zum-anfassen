# AI Infrastructure and Operations: NCA-AIIO Exam Prep – companion repository

Files for the course **AI Infrastructure and Operations: NCA-AIIO Exam Prep** (German: *KI-Infrastruktur und
-Betrieb: Vorbereitung auf die NCA-AIIO*; formerly *NCA-AIIO hands-on* / *NCA-AIIO zum Anfassen*) by ITDrills, a
hands-on preparation for the **NVIDIA-Certified Associate: AI Infrastructure and Operations (NCA-AIIO)** exam.

The course will be published soon on itdrills.de (German) and itdrills.com (English):

- Course (English): `https://itdrills.com/books/nca-aiio` (link goes live with the course)
- Course (German): `https://itdrills.de/buecher/nca-aiio` (link goes live with the course)

The course needs no GPU. It runs on two Ubuntu 24.04 VMs and practises every exam domain with real
tools: measuring CPU, memory and network, working out power, cooling and memory sizing from data
sheets, RDMA with Soft-RoCE, a BMC emulator with Redfish and IPMI, Slurm with GPUs as generic
resources, and Kubernetes with NVIDIA's GPU Operator and DCGM exporter on simulated GPUs
(NVIDIA `nvml-mock`). What cannot be built in a lab is marked as "concept only" in the course and
practised with calculations and exam-style questions.

This course is not affiliated with or endorsed by NVIDIA and contains no official exam material.

## Course overview

| Day | Topic | Folders in this repository |
|---|---|---|
| 0 | Preparation: the site – two VMs, the tools and the lab network | `laptop/tag00`, `aiio1/tag00`, `aiio2/tag00` |
| 1 | AI, ML, deep learning and why now | `aiio1/tag01` |
| 2 | Training versus inference | `aiio1/tag02` |
| 3 | The NVIDIA software stack | `aiio1/tag03` |
| 4 | GPU versus CPU | `aiio1/tag04` |
| 5 | A GPU server from the inside | `aiio1/tag05` |
| 6 | Power, cooling, building | `aiio1/tag06` |
| 7 | Networks for AI workloads | `aiio1/tag07` |
| 8 | Fast network options and DPUs | `aiio1/tag08` |
| 9 | Scaling – clusters, SuperPOD, on-prem versus cloud | `aiio1/tag09` |
| 10 | Managing and monitoring the data centre | `aiio1/tag10`, `aiio2/tag10` |
| 11 | Distributing jobs with Slurm | `aiio1/tag11` |
| 12 | Distributing jobs with Kubernetes | `aiio1/tag12` |
| 13 | Monitoring and sharing GPUs | `aiio1/tag13` |
| 14 | Exam training and competition – the silent bakery | `aiio1/tag14` |
| Appendix A | Cheat sheet: the lab, commands for each day, key figures with source, the exam domains | – |
| Appendix B | Practice exam: 50 questions in 60 minutes, weighted like the exam domains | – |
| Appendix C | Error catalogue: real error messages from the course with cause and fix | – |
| Appendix D | Cleaning up and rebuilding the lab | – |

When you are done, **Appendix D** shows what is installed where after Day 14, what does not survive a reboot (the
Soft-RoCE device `rxe0` has to be created again), how to take the lab down in the reverse order of the build, and which
days you need if you only want to rebuild one part. It needs no file from this repository.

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
| `aiio1/tag04` | 4 | GPU vs. CPU: uv project `ofenvergleich` (`pyproject.toml`, `uv.lock`: NumPy 2.5.5, threadpoolctl 3.8.0), `matmul.py` (matrix multiplication: GFLOP/s and arithmetic intensity for a given size and number format, best of three runs), `band.py` (vector addition: memory bandwidth in GB/s, a memory-bound counterpart for the roofline model), `reihe.cu` (a SIMT kernel: one thread per element) and `form.cu` (a Tensor Core kernel with `wmma`, 16 x 16 x 16 in FP16 with FP32 accumulation) – compile them to PTX/SASS for `sm_90` inside the CUDA devel image; they cannot run without a GPU |
| `aiio1/tag05` | 5 | A GPU server from the inside: `ofenplan.py` (memory rule of thumb: parameters in billions × bytes per parameter → minimum number of GPUs and servers, with input checks; e.g. `python3 ofenplan.py 70 16 80 8` for full fine-tuning of a 70B model on 80 GB GPUs). The simulated GPUs for `nvidia-smi topo -m` come from NVIDIA's `nvml-mock` and need no file from this repository |
| `aiio1/tag06` | 6 | Power, cooling, building: `rack-rechner.py` (checks a rack of servers against the power and cooling budget, rack units and floor load; prints kW, BTU/h, weight and kg/m², the maximum number of servers per limit, and exits with 1 if a limit is exceeded; e.g. `python3 rack-rechner.py --server 4 --kw 10.2 --kg 130.45 --he 8 --budget-kw 42 --boden 1000` for four DGX H100). Fixed values from NVIDIA's DGX SuperPOD data center design guide: 48 U, empty rack 158 kg, footprint 600 × 1200 mm |
| `aiio1/tag07` | 7 | Networks for AI workloads: `teigprobe.py` (ring all-reduce estimate: each GPU sends S × 2(n−1)/n; prints the factor, the data sent per GPU and the minimum time for a given gradient size, GPU count and bandwidth per GPU; exits with 1 or 2 on invalid input; e.g. `python3 teigprobe.py --gb 14 --gpus 8 --gbit 400` for a 7B model in FP16 on eight GPUs with one 400 Gb/s NIC each). Soft-RoCE (`rdma_rxe`), `iperf3` and `perftest` are Ubuntu packages and need no file from this repository |
| `aiio1/tag08` | 8 | Fast network options and DPUs: `fattree.py` (sizes a two-tier, non-blocking fat-tree: leaf and spine switches and cables for a given number of GPU ports and switch radix; exits with 1 if the ports do not fit into two tiers or the input is invalid, 2 if `--ports` is missing; e.g. `python3 fattree.py --ports 1016` gives 32 leaf and 16 spine switches with 64-port switches, as in NVIDIA's DGX SuperPOD H100 reference architecture for four scalable units). The WireGuard tunnel, `openssl speed` and `ethtool` steps use Ubuntu packages and need no file from this repository; the WireGuard keys are generated in the lab and never stored here |
| `aiio1/tag09` | 9 | Scaling, SuperPOD, on-prem vs. cloud: `checkpoint.py` (checkpoint size from parameters × bytes per parameter, default 16 for mixed-precision training with Adam, and the time training stands still while it is written at a given storage rate; e.g. `python3 checkpoint.py --mrd 70 --gbs 20` gives 1120 GB and 56 s) and `tco.py` (cost per *used* GPU hour of an owned server from purchase price, service life, power, PUE, electricity price and utilisation, compared with a cloud price per GPU hour, plus the break-even utilisation; all prices are your own assumptions). Both exit with 1 on invalid values and 2 if a required option is missing. The `fio` measurements use the Ubuntu package and need no file from this repository |
| `aiio1/tag10`, `aiio2/tag10` | 10 | Managing and monitoring the data center: on aiio2 two BMC simulators – OpenIPMI's `ipmi_sim` (`ofen.sdrs`: sensor data records for a GPU and an inlet temperature sensor, compile with `sdrcomp -o ofen.bsdr ofen.sdrs` and copy to `/var/lib/ipmi_sim/ofen01/sdr.20.main`; `lan.conf`: LAN channel on the lab address only, UDP 623, one admin user; `ofen.emu`: BMC, SEL and sensors with thresholds 80/87/95 °C; `schalttafel.sh`: power switch called by `ipmi_sim`; start with `sudo ipmi_sim -c lan.conf -f ofen.emu -s /var/lib`) and sushy-tools' Redfish emulator (`emulator.conf`: fake driver with two systems `ofen01`/`ofen02`, basic auth from an htpasswd file you create with `htpasswd -B -c hausmeister.htpasswd hausmeister`); on aiio1 `ofenwaechter.py` (reads the temperature sensors with `ipmitool -E` and exits with 0 OK, 1 warning, 2 critical, 3 unknown) |
| `aiio1/tag11` | 11 | Distributing jobs with Slurm: `slurm.conf` (cluster `baeckerei`, controller and accounting on aiio1, nodes aiio1 and aiio2 with four GPUs each as GRES, partitions `backen` (10 min) and `probe` (1 min), `DefMemPerCPU=500`, accounting with `gres/gpu`; identical on both VMs), `gres.conf` (GPUs as placeholder character devices `/var/lib/ofen/nvidia[0-3]`, create them with `sudo mknod -m 666 /var/lib/ofen/nvidiaN c 195 N` – no GPU needed), `slurmdbd.conf` (goes to `/etc/slurm/` on aiio1, owner `slurm`, mode 600; contains the lab-only database password), `ofenauftrag.sh` (batch job with `--gres=gpu:h100:2` that prints `CUDA_VISIBLE_DEVICES`) |
| `aiio1/tag12` | 12 | Distributing jobs with Kubernetes: `backhalle.yaml` (kind cluster `baeckerei` with a control plane and two labelled workers, `backhalle=ofenhalle` and `backhalle=teigkueche`), `mokka-werte.yaml` (Helm values for NVIDIA's `nvml-mock` 0.8.0: profile `h100`, only on the `ofenhalle` node), `operator-werte.yaml` (Helm values for the NVIDIA GPU Operator v26.7.3 on `nvml-mock`, unchanged from NVIDIA's guide), `ofenprobe.yaml` (pod with `nvidia.com/gpu: 2`), `brezelband.yaml` (deployment with two GPUs per pod, toleration for the `nvidia.com/gpu` taint and a `nodeSelector` on the GFD label `nvidia.com/gpu.product`), `grossauftrag.yaml` (9 GPUs – stays pending), `halber-ofen.yaml` and `ungleich.yaml` (rejected on purpose: `0.5` GPUs, requests ≠ limits), `kollegenband.yaml` (deliberately broken for the diagnosis exercise: `nodeSelector` `H100` instead of `NVIDIA-H100-80GB-HBM3`) |
| `aiio1/tag13` | 13 | Monitoring and sharing GPUs: `leitstand-werte.yaml` (Helm values for kube-prometheus-stack 95.0.0 as release `leitstand`: Grafana admin password for the lab only, node-exporter off, 2-day retention, 15 s scrape/evaluation), `operator-werte.yaml` (GPU Operator values from Day 12 plus `dcgmExporter.serviceMonitor.additionalLabels.release: leitstand`, so Prometheus picks up the DCGM exporter), `operator-werte-zeitscheiben.yaml` (the same with `devicePlugin.config` pointing to the time-slicing ConfigMap), `zeitscheiben.yaml` (time-slicing ConfigMap, 4 replicas per GPU), `ofenalarm.yaml` (PrometheusRule: framebuffer used/(used+free) > 0.9 and GPU temperature > 85 °C, each for 1 minute), `teigband.yaml` (10 pods with one GPU each on 8 time-sliced GPUs), `brezelband.yaml` (Day 12 deployment with `nodeSelector` `NVIDIA-H100-80GB-HBM3-SHARED`) |
| `aiio1/tag14` | 14 | Exam practice and competition ("the silent bakery"): `nachtschicht.yaml` (deployment with one GPU, toleration for the `nvidia.com/gpu` taint and a `nodeSelector` on `nvidia.com/gpu.product`; the Kubernetes station of the check list, tested with `kubectl wait --for=condition=Ready pod -l app=nachtschicht --timeout=30s`). The four faults (GRES count in `gres.conf` on aiio2, an extra taint, a misspelled ServiceMonitor label in the Day 13 operator values, an iptables rule that drops RoCE packets over 1000 bytes on aiio2 with a systemd timer as safety net) are built in by hand as described in the course; no fault files are shipped here |

The course text explains every file step by step; the files are not meant as a ready-made setup. You
create and edit them yourself with `nano`, and this repository is there to compare. Comments and names
are in German, as in the course. Addresses (`172.16.0.x`) are examples – replace them with your own.
No keys or tokens are included. The only passwords are lab-only examples: `ofen-labor-10` for the Day 10 BMC
simulators (`aiio2/tag10/lan.conf`, and the htpasswd file you create) and `kontobuch-labor-11` for the Day 11
Slurm accounting database (`aiio1/tag11/slurmdbd.conf`) – never reuse them anywhere real.

## Versions (checked 2026-12-11)

All versions below were installed and used in the course lab; each day notes when it was checked.

Day 0 (checked 2026-12-09): Ubuntu 24.04.5 · Docker 29.1.3 (`docker.io`) · kind v0.33.0 · kubectl v1.37.4 · Helm v4.3.3 ·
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

Day 4 (checked 2026-12-10): NumPy 2.5.5 (OpenBLAS 0.3.34) · threadpoolctl 3.8.0 · sysbench 1.0.20 (Ubuntu package) ·
nvcc 13.5.79. Inside `aiio1/tag04`, run e.g. `OMP_NUM_THREADS=1 uv run python matmul.py 4096 float64` (one thread) and
`uv run python band.py 100000000`. `uv run python -m threadpoolctl -i numpy` shows how many threads OpenBLAS uses.
`matmul.py 1024 float16` is deliberately slow on a CPU (about a minute). The CUDA files are compiled, not run:
`docker run --rm -v "$PWD":/arbeit -w /arbeit nvcr.io/nvidia/cuda:13.5.1-devel-ubuntu24.04 nvcc -arch=sm_90 -ptx form.cu -o form.ptx`.

Day 5 (checked 2026-12-10): Python 3.12.3 (standard library only) · NVIDIA `nvml-mock` 0.8.0 (Helm chart
`oci://ghcr.io/nvidia/k8s-test-infra/chart/nvml-mock`, image `ghcr.io/nvidia/nvml-mock:0.8.0` with `nvidia-smi`
580.65.06). The course starts the image with plain Docker – no Kubernetes – and mounts one of the chart's GPU
profiles: `docker run -d --name ofen-h100 -v $HOME/aiio/tag05/nvml-mock/profiles/h100.yaml:/etc/nvml-mock/config.yaml:ro
-e MOCK_NVML_CONFIG=/etc/nvml-mock/config.yaml ghcr.io/nvidia/nvml-mock:0.8.0 sleep infinity`, then
`docker exec ofen-h100 nvidia-smi topo -m`. All GPU values come from the profile, not from hardware. `ofenplan.py`
gives a lower bound without activations or KV cache.

Day 6 (checked 2026-12-10): Python 3.12.3 (standard library only, `argparse`) · GNU units 2.23 · lm-sensors 3.6.0
(Ubuntu packages). `rack-rechner.py` expects kilograms and kilowatts – data sheets often list pounds and BTU/h first;
convert with e.g. `units -t "287.6 lb" kg` (note: GNU units spells the unit `btu`, not `BTU`). The rack budget and
floor load you pass in are your data center's values; the course uses 15 kW, 42 kW and 1000 kg/m² as examples.
Power limits are practised on the simulated GPUs from Day 5 (`nvidia-smi -pl 450` inside the `nvml-mock` container).

Day 7 (checked 2026-12-10): Ubuntu kernel 6.8.0-155 with `linux-modules-extra-$(uname -r)` (for `rdma_rxe`) ·
rdma-core / ibverbs-utils 50.0 · perftest 24.01.0 (`ib_write_bw` reports version 6.20) · iperf3 3.16 · Python 3.12.3
(standard library only). Soft-RoCE emulates an RDMA NIC in the kernel: the tools and packets are real (RoCE v2 = UDP
port 4791, `active_mtu 1024` on a 1500-byte Ethernet MTU), the bandwidth is not – in the course lab it was about ten
times lower than TCP. `teigprobe.py` gives a bandwidth-only lower bound without latency or overlap.

Day 8 (checked 2026-12-11): iperf3 3.16 · ethtool 6.7 · OpenSSL 3.0.13 (`openssl speed`) · wireguard-tools 1.0.20210914 ·
Python 3.12.3 (standard library only). `fattree.py` returns the minimum number of switches for a non-blocking two-tier
fat-tree; real reference architectures may plan extra spines for later growth (NVIDIA's table uses 16 spines for three
scalable units, the formula gives 12). InfiniBand, Spectrum-X, NVLink Switch and BlueField DPUs are concept only.

Day 9 (checked 2026-12-11): fio 3.36 · GNU units 2.23 · Python 3.12.3 (standard library only). The example prices
used with `tco.py` in the book (EUR 300,000 per 8-GPU server, EUR 3 per cloud GPU hour) are assumptions for the
exercise, not quotes. Storage guidelines and scalable units of the DGX SuperPOD are concept only.

Day 10 (checked 2026-12-11): OpenIPMI 2.0.33 (`ipmi_sim` reports 1.0.13) · ipmitool 1.8.19 · sushy-tools 2.2.0 (PyPI, in a
venv: `python3 -m venv ~/aiio/tag10/redfish`, then `~/aiio/tag10/redfish/bin/pip install sushy-tools==2.2.0`) · apache2-utils
2.4.58 (`htpasswd`) · Python 3.12.3. The old simulator only speaks IPMI cipher suite 3 (`ipmitool -I lanplus -C 3 …`);
`-C 17` fails with "invalid authentication algorithm". On real BMCs use 17. Both simulators listen on aiio2's lab
address only (172.16.0.83) – adjust `lan.conf` and `emulator.conf` to yours. Base Command Manager is concept only.

Day 11 (checked 2026-12-11): Slurm 23.11.4 (Ubuntu packages `slurmctld`, `slurmd`, `slurmdbd`, `slurm-client`,
23.11.4-1.2ubuntu5) · munge 0.5.15 · MariaDB 10.11.14. Copy `/etc/munge/munge.key` from aiio1 to aiio2 (each install
creates its own key, which gives "Invalid credential"). Without `File=` in `gres.conf`, Slurm ignores the GPUs
("Ignoring file-less GPU") and marks the nodes invalid. Without slurmdbd, `sbatch` jobs stayed pending with
`InvalidAccount` in our tests, so accounting is part of the setup. Enroot/Pyxis are concept only.

Day 12 (checked 2026-12-11): kind v0.33.0 (node image `kindest/node:v1.37.0`) · kubectl v1.37.4 · Helm v4.3.3 · NVIDIA
`nvml-mock` 0.8.0 (chart from Day 5) · NVIDIA GPU Operator v26.7.3 (`helm repo add nvidia https://helm.ngc.nvidia.com/nvidia`;
brings k8s-device-plugin v0.20.2, Node Feature Discovery v0.20.1, dcgm-exporter 4.7.0-4.9.0-distroless) · CUDA image
`nvcr.io/nvidia/cuda:13.5.1-base-ubuntu24.04`. Install the operator with `-f operator-werte.yaml`, not with `--set`, and
avoid v26.7.1/v26.7.2 with `nvml-mock` (NVIDIA's guide explains both). `kind load docker-image` failed for the
multi-platform `nvml-mock` image with Docker 29 (`content digest … not found` for the arm64 variant that was never
pulled); let the node pull the image instead. Kueue and Run:ai are concept only.

Day 13 (checked 2026-12-11): kube-prometheus-stack 95.0.0 (`helm repo add prometheus-community https://prometheus-community.github.io/helm-charts`;
Prometheus v3.16.0, Alertmanager v0.35.1, Grafana 13.4.0) · NVIDIA Grafana dashboard from dcgm-exporter tag 4.9.0
(`https://raw.githubusercontent.com/NVIDIA/dcgm-exporter/4.9.0/grafana/dcgm-exporter-dashboard.json`, SHA-256
`04ef4af90c955025c6c442f1f79a67c125d8ac84df8da72f6857ffada50dc4df`; not copied here, load it as a ConfigMap labelled
`grafana_dashboard=1`). If the GPU Operator was installed before the ServiceMonitor CRD existed, restart the operator once
so it creates the ServiceMonitor. The operator does not watch the time-slicing ConfigMap: after changing it, restart the
`nvidia-device-plugin-daemonset` and `gpu-feature-discovery` DaemonSets. MIG is shown at runtime inside `nvml-mock` only
(visible, not allocatable); MPS, vGPU and passthrough are concept only.

Day 14 (checked 2026-12-11): no new software. Uses Slurm 23.11.4 (Day 11), the Day 12/13 cluster with GPU Operator
v26.7.3 and kube-prometheus-stack 95.0.0, `rxe0` from Day 7, `jq` 1.7.1, `iptables` 1.8.10, GNU units 2.23. With Helm 4,
removing `dcgmExporter.serviceMonitor.additionalLabels` from the values file makes `helm upgrade` fail
(`additionalLabels in body must be of type object: "null"`); use `additionalLabels: {}` instead. Under the iptables fault,
`ib_write_bw` with Soft-RoCE hangs instead of failing – always wrap it in `timeout 30` (exit code 124).

## License

MIT, except `*/tag00/hosts.debian.tmpl`: it is a modified copy of the cloud-init template
`hosts.debian.tmpl` and keeps cloud-init's dual license (Apache-2.0 or GPL-3.0), and `aiio1/tag12/operator-werte.yaml`:
it is copied from NVIDIA's k8s-test-infra documentation (`docs/guides/gpu-operator.md`, tag v0.8.0) and keeps its
Apache-2.0 license; `aiio1/tag13/operator-werte.yaml` and `aiio1/tag13/operator-werte-zeitscheiben.yaml` are modified versions of that file
(ServiceMonitor label, time-slicing config) under the same Apache-2.0 license.
