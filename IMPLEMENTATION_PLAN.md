# Proxmox n8n Bridge - Implementation Plan

## 🎯 Goal
Allow n8n to control Proxmox VMs (Start, Stop, Snapshot) safely via Webhooks, without exposing the root Proxmox API directly to the internet.

## 🏗️ Architecture

### 1. The Agent (`agent/`)
A lightweight Python (FastAPI) server running on the Proxmox Node (or an LXC with PVE admin privileges).
*   **Security**: Verifies a shared `API_KEY` header.
*   **Scope**: Only allows specific `qm` commands (start, stop, shutdown, reboot, snapshot).
*   **Tech**: Python 3.11+, FastAPI, Systemd.

### 2. The Workflow (`n8n/`)
A template n8n workflow that:
*   Accepts a Trigger (e.g., Webhook from Uptime Kuma "Service Down").
*   Calls the Bridge Agent to restart the VM.
*   Sends a notification (Telegram/Slack) "Rebooting VM 105...".

## 📋 Implementation Steps
1.  [ ] **Python Agent**: `pve_bridge.py`
2.  [ ] **Systemd Service**: `proxmox-bridge.service`
3.  [ ] **n8n Workflow**: `auto-healing.json`
4.  [ ] **Documentation**: `README.md`
5.  [ ] **Push to GitHub**

## 🔐 Security Checks
- [ ] Agent listens on localhost or specific IP only (user config).
- [ ] API Key is mandatory.
- [ ] Inputs (VMID) are validated (integers only) to prevent injection.
