# AI Foundry Agent Examples

This repository contains example scripts and tests for the AI Foundry agent framework and sample apps (OpenAI/Azure integrations). It is a small collection of example entrypoints and tests used for local development and CI.

Contents
- Top-level example scripts for different runtime configurations (local, Azure OpenAI, streaming).
- A lightweight pytest suite under `tests/` used for sanity checks and CI.

Quickstart

1. Create a Python virtual environment and install requirements:

```powershell
python -m venv .venv
.\.venv\Scripts\Activate.ps1
pip install -r requirements.txt
```

2. Run tests:

```powershell
pytest -q
```

Notes
- This repository is a set of examples intended for local experimentation. It does not include any secrets. If you use cloud APIs (Azure/OpenAI), set credentials via environment variables as required by their SDKs.

License

This project is licensed under the MIT License - see LICENSE for details.

## Additional Information

### Azure AI Foundry Local

Azure AI Foundry Local ("Foundry Local") provides the ability to run AI models close to your users — on-device or on-premises — enabling low-latency inference and offline scenarios. This repository includes small examples that show how a Foundry Local manager might be used to start a local service and call a model endpoint.

### Azure Agent Framework

The Azure Agent Framework is a pattern and set of libraries for building autonomous agents and orchestrations that integrate with Azure AI services. It helps structure conversations, tool usage, and background actions for multi-turn agent workflows.

### Azure AI Foundry SDK

This repo references a `foundry_local` package (a local SDK/wrapper used to manage models and endpoints in a Foundry Local installation). If you're using an official Foundry SDK, consult the vendor's SDK docs for installation and usage details.

### OpenAI Python SDK

The OpenAI Python SDK (`openai` package) is the official client library for calling OpenAI APIs. This repository contains examples that optionally use the `openai` package for cloud-based models and completions.

