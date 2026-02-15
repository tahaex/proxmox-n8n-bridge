import os
import subprocess
import logging
from typing import Literal
from fastapi import FastAPI, HTTPException, Security, status
from fastapi.security import APIKeyHeader
from pydantic import BaseModel, Field
from dotenv import load_dotenv

# --- Configuration ---
load_dotenv()
API_KEY = os.getenv("API_KEY", "netics-secret-key-change-me")
HOST = os.getenv("HOST", "0.0.0.0")
PORT = int(os.getenv("PORT", 8000))

# --- Logging ---
logging.basicConfig(level=logging.INFO, format='%(asctime)s - %(name)s - %(levelname)s - %(message)s')
logger = logging.getLogger("pve-bridge")

# --- App & Security ---
app = FastAPI(title="Proxmox n8n Bridge", version="1.0.0")
api_key_header = APIKeyHeader(name="X-API-Key", auto_error=False)

def verify_api_key(api_key: str = Security(api_key_header)):
    if api_key != API_KEY:
        logger.warning(f"Unauthorized access attempt with key: {api_key}")
        raise HTTPException(
            status_code=status.HTTP_403_FORBIDDEN,
            detail="Could not validate credentials"
        )
    return api_key

# --- Data Models ---
class VMActionRequest(BaseModel):
    vmid: int = Field(..., gt=99, lt=100000, description="Proxmox VM ID")
    action: Literal["start", "stop", "shutdown", "reboot", "status"]

class SnapshotRequest(BaseModel):
    vmid: int
    snapname: str = Field(..., min_length=1, max_length=50)

# --- Routes ---

@app.get("/")
def health_check():
    return {"status": "online", "system": "proxmox-n8n-bridge"}

@app.post("/api/vm/action", dependencies=[Security(verify_api_key)])
def control_vm(request: VMActionRequest):
    """
    Control a VM state (start/stop/reboot).
    """
    logger.info(f"Received action '{request.action}' for VM {request.vmid}")
    
    # Status check is special
    if request.action == "status":
        result = run_qm_command(["status", str(request.vmid)])
        return {"vmid": request.vmid, "status": result.strip()}

    # All other actions
    cmd = [request.action, str(request.vmid)]
    output = run_qm_command(cmd)
    
    return {
        "vmid": request.vmid,
        "action": request.action,
        "result": "success",
        "output": output
    }

@app.post("/api/vm/snapshot", dependencies=[Security(verify_api_key)])
def snapshot_vm(request: SnapshotRequest):
    """
    Create a snapshot of a VM.
    """
    logger.info(f"Creating snapshot '{request.snapname}' for VM {request.vmid}")
    cmd = ["snapshot", str(request.vmid), request.snapname]
    output = run_qm_command(cmd)
    
    return {
        "vmid": request.vmid,
        "action": "snapshot",
        "snapname": request.snapname,
        "output": output
    }

# --- Helpers ---
def run_qm_command(args: list[str]) -> str:
    """
    Runs a `qm` command safely.
    Example args: ["start", "100"]
    """
    command = ["/usr/sbin/qm"] + args
    
    try:
        # Check if qm exists (for dev/test on non-Proxmox)
        if not os.path.exists("/usr/sbin/qm"):
            if os.getenv("DEV_MODE"):
                return "Dev Mode: Command simulated"
            raise FileNotFoundError("qm command not found. Is this a Proxmox node?")

        process = subprocess.run(
            command, 
            capture_output=True, 
            text=True, 
            check=True,
            timeout=30 # Safety timeout
        )
        return process.stdout.strip()
        
    except subprocess.CalledProcessError as e:
        logger.error(f"Command failed: {e.cmd}. Error: {e.stderr}")
        raise HTTPException(status_code=500, detail=f"Proxmox Error: {e.stderr.strip()}")
    except Exception as e:
        logger.error(f"System error: {str(e)}")
        raise HTTPException(status_code=500, detail=str(e))

if __name__ == "__main__":
    import uvicorn
    uvicorn.run(app, host=HOST, port=PORT)
