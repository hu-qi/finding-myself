# Finding MySelf Network 🧠✨

> **"Know Yourself in the Digital Age."**

Finding MySelf Network is a decentralized, AI-agent powered personal reflection network. It acts as a "Digital Twin" that captures your fragmented digital presence and synthesizes it into deep personal insights and growth guidance.

Built on the [OpenAgents](https://openagents.org) framework and powered by **DeepSeek-v3.2-exp**.

---

## 🌟 Why Finding MySelf?

In the current era, our data is scattered across GitHub, social media, and various work platforms. We lack a unified mirror that reflects our progress, psychological state, and growth.

**Finding MySelf** solves this by:

1. **Automated Tracking**: Silently gathering your digital footprints.
2. **Deep Profiling**: Analyzing the "why" and "how" behind your work.
3. **Socratic Guidance**: Proactively engaging you in meaningful dialogue to prevent burnout and spark inspiration.

---

## 🏗️ The Internal Committee (Agents)

| Role             | Agent               | Mission                                                                                    |
| :--------------- | :------------------ | :----------------------------------------------------------------------------------------- |
| 📂 **Archivist** | `Digital Archivist` | The memory. Collects and categorizes your technical and social footprints.                 |
| 📊 **Profiler**  | `Growth Profiler`   | The brain. Maps your skills, detects emotional patterns, and identifies growth milestones. |
| ✨ **Guide**     | `Reflective Guide`  | The heart. Embodies an empathetic mentor that talks to you based on your unique profile.   |

---

## 🚀 Getting Started

### 1. Prerequisites

- Python 3.10+
- [uv](https://github.com/astral-sh/uv) (Recommended fast package manager)
- DeepSeek or OpenAI-compatible API Key

### 2. Quick Launch

Clone the repository and run the one-click orchestration script:

```bash
git clone https://github.com/hu-qi/finding-myself.git
cd finding-myself
# Set up your .env in finding_myself_network/
./start_network.sh
```

### 3. Experience the Studio

Visit [http://localhost:8050/](http://localhost:8050/) to join your personal reflection room. Try talking to `@guide` in a Direct Message!

---

## 🛡️ Privacy & Security

We believe personal reflection should be private.

- **Local First**: All logs and network DBs stay on your machine.
- **Encrypted Storage**: Sensitive metadata is protected by the `MemoryVault` mod using AES-256 (Fernet) encryption.

---

## 🗺️ Roadmap & Contributing

- [x] Multi-agent event collaboration bus.
- [x] Socratic dialogue engine for Guide Agent.
- [x] Encrypted memory vault for personal data.
- [ ] Integration with real-time GitHub/LinkedIn webhooks.
- [ ] Visual growth dashboard in the Studio.

We welcome contributions! Please see our [PRD](PRD.md) for deeper technical design and feel free to open an issue.

---

## 📜 License

MIT License. Created by [Hu Qi](https://github.com/hu-qi).
