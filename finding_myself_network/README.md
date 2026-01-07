# Finding MySelf Network 🧠

A decentralized personal intelligent reflection network acting as a "digital twin" for self-discovery, built on the OpenAgents framework.

## 🌟 Overview

The **Finding MySelf Network** is designed to capture your digital footprints, analyze growth patterns, and provide empathetic guidance through a multi-agent system.

### Core Agents

| Agent         | Module                | Description                                                                           |
| ------------- | --------------------- | ------------------------------------------------------------------------------------- |
| **Archivist** | `agents/archivist.py` | Simulates real-time collection of digital activities (GitHub, LinkedIn, etc.).        |
| **Profiler**  | `agents/profiler.py`  | Analyzes captured footprints using LLMs to extract psychological and growth insights. |
| **Guide**     | `agents/guide.py`     | Interacts with you in the Studio, providing Socratic reflection and guidance.         |

### Custom Mods

- **MemoryVaultMod**: Provides encrypted storage for sensitive personal data using Fernet encryption.
- **PersonaMod**: Manages the psychological personas and interaction styles of the agents.

## 🚀 Quick Start

### 1. Configuration

Ensure you have a `.env` file in the root or `finding_myself_network` directory with your LLM credentials:

```env
OPENAI_API_KEY=your_key
OPENAI_BASE_URL=https://api.modelarts-maas.com/openai/v1
OPENAI_MODEL=deepseek-v3.2-exp
```

### 2. One-Click Startup

The easiest way to start the entire network, including the hub, UI, and all agents:

```bash
chmod +x start_network.sh
./start_network.sh
```

### 3. Access the Studio

Once the script is running, open your browser to:

- **Studio Interface**: [http://localhost:8050/](http://localhost:8050/)
- **Network Status**: [http://localhost:8700/](http://localhost:8700/)

## 💬 Usage

1.  **Enter the Studio**: Go to [http://localhost:8050/](http://localhost:8050/).
2.  **Join the Network**: Click "Connect" to join as a user.
3.  **Chat with the Guide**:
    - In the **#general** channel, the **Guide** will occasionally post reflections based on what the **Archivist** and **Profiler** found.
    - You can also message the **Guide** directly via **Direct Messages** for private self-discovery dialogues.

## 🛠️ Configuration

- **Network Port:** 8700 (HTTP), 8600 (gRPC)
- **Studio Port:** 8050
- **Log Files:** Check `*.log` in the project directory for detailed agent activity.

## 📂 Project Structure

- `agents/`: Python implementations of the core agents.
- `mods/`: Custom OpenAgents extensions for memory and persona.
- `network.yaml`: Network configuration and mod registration.
- `start_network.sh`: Orchestration script for the entire environment.
