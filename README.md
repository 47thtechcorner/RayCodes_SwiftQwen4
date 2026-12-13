<div align="center">
  <a href="https://youtu.be/6_v5d4VAW8Q">
    <img src="https://img.youtube.com/vi/6_v5d4VAW8Q/0.jpg" alt="Swift Qwen4: 54% Faster Thinking & 72% Coding Accuracy! (Local Setup)">
  </a>
  <h3>📺 <a href="https://youtu.be/6_v5d4VAW8Q">Watch the full tutorial on YouTube</a></h3>
</div>

# Swift-Qwen4-35B-A3B: Half-Token Local Reasoning

[![License: Apache 2.0](https://img.shields.io/badge/License-Apache_2.0-blue.svg)](https://huggingface.co/ukisai/Swift-Qwen4-35B-A3B)
[![Model: 35B-A3B MoE](https://img.shields.io/badge/Architecture-35B_MoE_(3.8B_Active)-emerald.svg)](https://huggingface.co/ukisai/Swift-Qwen4-35B-A3B)
[![Terminal-Bench 2.1](https://img.shields.io/badge/Terminal--Bench_2.1-77.12%25-amber.svg)](https://huggingface.co/ukisai/Swift-Qwen4-35B-A3B)
[![GGUF Footprint](https://img.shields.io/badge/IQ3__XXS_%2B_Q8_PLE-15.54GB_%2B_21.76GB-purple.svg)](https://huggingface.co/ukisai/Swift-Qwen4-35B-A3B-GSQ-RCO-GGUF)

> **Swift-Qwen4-35B-A3B** is UkisAI's reasoning-efficient post-train of Alibaba's Qwen4-35B-A3B Mixture-of-Experts model—cutting median thinking tokens by **54.2%** on Terminal-Bench 2.1 while improving coding, math, and agentic accuracy, and streaming its 20.5B N-gram table from SSD via `llama-server`.

---

## 📊 Production Test Workflows

| Workflow | Capability Tested | Input Artifact | Expected Deliverable |
| :--- | :--- | :--- | :--- |
| **Python Repo Doctor** | Finds hidden bugs and risky imports | Multi-file app folder with planted errors | Interactive dark dependency map and fix patch |
| **Sales Chart & Data Analyst** | Cleans messy dates and spots outliers | Real-world 500-row sales sheet with gaps | Four-panel chart dashboard and cleaned sheet |
| **Workflow Automation Builder** | Turns recorded steps into runnable code | Sequential app action trace and screen states | Four-step visual guide and Python script |

---

## 🚀 Quick Start (Windows PowerShell)

### Step 1: Setup Environment, Download Weights & Start Local Server

```powershell
python -m venv .venv; .\.venv\Scripts\Activate.ps1; python -m pip install --upgrade pip; python -m pip install requests pandas matplotlib pillow

winget install llama.cpp

mkdir models\swift-qwen4 -Force; python -m pip install -U huggingface_hub; hf download ukisai/Swift-Qwen4-35B-A3B-GSQ-RCO-GGUF --include "*IQ3_XXS-00001-of-00002.gguf" "ngram/*Q8_0*" --local-dir models\swift-qwen4

llama-server -m ".\models\swift-qwen4\Swift-Qwen4-35B-A3B-GSQ-RCO-IQ3_XXS-00001-of-00002.gguf" --ple ".\models\swift-qwen4\ngram\Qwen4-35B-A3B-ngram-Q8_0.gguf_file" --jinja -fa on -ngl 0 -c 2048 -t 6 --reasoning-effort xhigh --port 8080
```

### Step 2: Run Production Pipeline

In a second PowerShell window with `.venv` activated:

```powershell
python main.py
```

*(Optional: Override the endpoint with `$env:AI_BASE_URL`, `$env:AI_API_KEY`, or `$env:AI_MODEL` if connecting to a remote OpenAI-compatible Swift-Qwen4 server.)*

---

## 🛠️ Practical Use Cases

- 🛡️ **Autonomous Codebase Auditing**: Inspect multi-file Python services, trace import blast radiuses, and generate minimal unified diff patches.
- 📊 **Messy CSV & Chart Intelligence**: Detect malformed timestamps, missing values, and statistical anomalies while generating publication-ready 4-panel plots.
- ⚡ **Workflow-to-Script Reconstruction**: Convert sequential UI action traces into structured 4-step workflows and executable Python automation scripts.
- 🩺 **Root-Cause Crash Triage**: Pinpoint cascading service failures in long logs using half the intermediate thinking tokens of base Qwen4.
- 💳 **Tunable Reasoning Effort**: Switch `--reasoning-effort` between `low`, `high`, and `xhigh` to balance latency against deep multi-step planning.

---

## 🗺️ Future Feature Roadmap

- 🚀 **MTP Speculative Decoding**: Enable Multi-Token Prediction drafting in `llama-server` for faster multi-token decode bursts.
- 🧠 **Layer-by-Layer GPU Offload Tuning**: Profile `-ngl 1`, `-ngl 2`, and `-ngl 4` against system RAM and NVMe SSD bandwidth.
- 🖼️ **Multimodal Vision Projector**: Attach the Qwen4 vision projector for direct screenshot and UI layout defect inspection.
- 🔄 **Side-by-Side Base vs. Swift A/B Runner**: Automated token-count and wall-clock comparison against base `Qwen4-35B-A3B`.

---

<sub>Keywords: swift qwen4, qwen4 35b a3b, ukisai swift qwen4, gsq rco, ssd weight streaming, qwen4 reasoning effort, mixture of experts, workflow automation ai, qwen4 35b gguf, ollama qwen4, polystrata qwen4, alibaba qwen4</sub>

