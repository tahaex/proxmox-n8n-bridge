# Proxmox n8n Bridge 🤖

<div align="center">

![n8n](https://img.shields.io/badge/n8n-FF6B6B?style=for-the-badge&logo=n8n&logoColor=white)
![FastAPI](https://img.shields.io/badge/FastAPI-009688?style=for-the-badge&logo=fastapi&logoColor=white)
![Proxmox](https://img.shields.io/badge/Proxmox-E57000?style=for-the-badge&logo=proxmox&logoColor=white)

**Securely Control Proxmox VMs from n8n Webhooks**
*Start, Stop, Reboot, and Snapshot VMs without exposing the root API.*

[Report Bug](https://github.com/tahaex/proxmox-n8n-bridge/issues) · [Request Feature](https://github.com/tahaex/proxmox-n8n-bridge/issues)

</div>

---

## 🚀 Features
*   **Secure Agent**: Python/FastAPI agent running locally on Proxmox.
*   **API Key Auth**: Bearer Token required for all requests.
*   **Whitelisted Actions**: Only allows `start`, `stop`, `shutdown`, `reboot`, `status`.
*   **Ready-to-use Workflow**: Importable JSON for n8n.

---

## 🛠️ Installation (On Proxmox Host)

### 1. Requirements
```bash
apt update && apt install python3-pip python3-venv
```

### 2. Install Agent
```bash
git clone https://github.com/tahaex/proxmox-n8n-bridge.git
cd proxmox-n8n-bridge/agent
python3 -m venv venv
source venv/bin/activate
pip install -r requirements.txt
```

### 3. Configuration
Create a `.env` file:
```bash
API_KEY=your-super-secret-key-123
HOST=0.0.0.0
PORT=8000
```

### 4. Run (Testing)
```bash
python pve_bridge.py
# Server will start on port 8000
```

---

## ⚡ Usage with n8n

### 1. Import Workflow
Import `n8n/auto-healing.json` into your n8n instance.

### 2. Configure Node
Update the **HTTP Request** node:
*   **URL**: `http://<PROXMOX-IP>:8000/api/vm/action`
*   **Header**: `X-API-Key: your-super-secret-key-123`
*   **Body**:
    ```json
    {
      "vmid": 105,
      "action": "reboot"
    }
    ```

---

## 🔒 Security Note
*   **Do not expose port 8000 to the public internet.**
*   Use a VPN (WireGuard/Tailscale) or run n8n on the same local network.
*   The agent runs commands as the user executing it (usually `root` on Proxmox). Secure your API Key!

---

## Team & Credits
**Engineered by Netics Team**
*   **Head of Engineering**: Taha Echakiri
*   **Focus**: Enterprise Automation & Secure Infrastructure

*Copyright © 2026 Netics. All Rights Reserved.*
