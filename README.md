# Proxmox n8n Bridge 🤖

<div align="center">

![n8n](https://img.shields.io/badge/n8n-FF6B6B?style=for-the-badge&logo=n8n&logoColor=white)
![Proxmox](https://img.shields.io/badge/Proxmox-E57000?style=for-the-badge&logo=proxmox&logoColor=white)
![Telegram](https://img.shields.io/badge/Telegram-26A5E4?style=for-the-badge&logo=telegram&logoColor=white)
![OpenAI](https://img.shields.io/badge/OpenAI-412991?style=for-the-badge&logo=openai&logoColor=white)

**Your Proxmox Homelab, Managed by AI, from Telegram.**

Talk to your infrastructure. Get answers. Give orders.

[Report Bug](https://github.com/tahaex/proxmox-n8n-bridge/issues) · [Request Feature](https://github.com/tahaex/proxmox-n8n-bridge/issues)

</div>

---

## 💬 What Is This?

An **AI SysAdmin Agent** that lives in your Telegram. You chat with it, it SSHs into your Proxmox node, runs diagnostics, and manages your VMs — all through natural conversation.

**Example Conversation:**
```
You:    "How's proxmini doing?"
Agent:  "✅ Node proxmini is healthy:
         CPU: 12% | RAM: 8.2/32 GB | Uptime: 14d
         VMs: 8 running, 2 stopped"

You:    "Start VM 105"
Agent:  "⚠️ I will execute: qm start 105
         This will boot the 'n8n-prod' VM.
         Shall I proceed? Reply YES to confirm."

You:    "YES"
Agent:  "✅ VM 105 started successfully."
```

---

## 🧠 Architecture

```
┌──────────────┐     ┌─────────────────────┐     ┌──────────────────┐
│   Telegram   │────▶│    n8n AI Agent      │────▶│   Proxmox Node   │
│   (You)      │◀────│  (GPT-4 + Memory)   │◀────│   (via SSH)      │
└──────────────┘     │                     │     └──────────────────┘
                     │  ┌───────────────┐  │     ┌──────────────────┐
                     │  │ SSH Tool      │  │────▶│  Proxmox API     │
                     │  │ API Tool      │  │     │  (Port 8006)     │
                     │  │ Memory        │  │     └──────────────────┘
                     │  └───────────────┘  │
                     └─────────────────────┘
```

**Nodes:**
| Node | Role |
|---|---|
| **Telegram Trigger** | Listens for your messages |
| **AI Agent** | Brain (GPT-4.1-mini). Decides what to check/do |
| **SSH Tool** | Executes commands on Proxmox (`qm list`, `free -h`, etc.) |
| **API Tool** | Calls Proxmox REST API for structured data |
| **Memory** | Remembers conversation per chat (session-based) |
| **Telegram Reply** | Sends the agent's response back to you |

---

## 🛡️ Safety System

The agent follows **strict rules** built into its system prompt:

| Action Type | Behavior |
|---|---|
| **Read** (status, list, check) | ✅ Executes immediately |
| **Write** (start, stop, reboot) | ⚠️ Asks for confirmation first |
| **Dangerous** (destroy, rm -rf, dd) | 🛑 Refuses unless explicitly overridden |

---

## 🚀 Setup

### Prerequisites
- n8n instance (self-hosted or cloud)
- Telegram Bot Token ([BotFather](https://t.me/BotFather))
- OpenAI API Key
- SSH access to your Proxmox node

### 1. Import Workflow
Import `n8n/proxmox-ai-agent.json` into your n8n instance.

### 2. Configure Credentials
In n8n, set up:
- **Telegram API**: Your Bot Token
- **OpenAI API**: Your API Key
- **SSH**: Host IP, username (`root`), and SSH Key/Password

### 3. Activate
Toggle the workflow to **Active**. Message your Telegram bot!

---

## 📁 Repository Structure
```
proxmox-n8n-bridge/
├── agent/
│   ├── pve_bridge.py       # Standalone FastAPI agent (alternative)
│   └── requirements.txt
├── n8n/
│   ├── proxmox-ai-agent.json  # ⭐ Main workflow (AI Agent)
│   └── auto-healing.json      # Simple webhook-based workflow
└── README.md
```

---

## 🔒 Security Notes
- **Never expose your n8n instance to the public internet** without auth.
- Use Tailscale/WireGuard for secure remote access.
- The SSH credentials stored in n8n grant full access — protect your instance.
- Consider restricting the Telegram bot to your chat ID only.

---

## 🤝 Contributing
Pull requests are welcome. Open an issue first for major changes.

---

**Engineered by the Netics Team**
**Head of Engineering** — Taha Echakiri

MIT License — Free and Open Source.
