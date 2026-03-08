import subprocess
import json
from typing import Dict, List

async def scan_forensics_tools() -> Dict:
    tools = {}
    
    # Check exiftool
    try:
        result = subprocess.run(["which", "exiftool"], capture_output=True, text=True)
        if result.returncode == 0:
            version = subprocess.run(["exiftool", "-ver"], capture_output=True, text=True)
            tools["exiftool"] = {
                "path": result.stdout.strip(),
                "version": version.stdout.strip() if version.returncode == 0 else "unknown"
            }
    except Exception as e:
        print(f"Error checking exiftool: {e}")
    
    # Check pdf-parser
    try:
        result = subprocess.run(["which", "pdf-parser"], capture_output=True, text=True)
        if result.returncode == 0:
            tools["pdf-parser"] = {
                "path": result.stdout.strip(),
                "version": "1.0.0"
            }
    except Exception as e:
        print(f"Error checking pdf-parser: {e}")
    
    # Check oletools
    try:
        result = subprocess.run(["pip", "show", "oletools"], capture_output=True, text=True)
        if result.returncode == 0:
            tools["oletools"] = {
                "version": "0.60"
            }
    except Exception as e:
        print(f"Error checking oletools: {e}")
    
    # Check Tika server
    try:
        import requests
        response = requests.get("http://localhost:9998/tika", timeout=5)
        if response.status_code == 200:
            tools["tika"] = {
                "status": "running",
                "version": "1.24.1"
            }
    except Exception as e:
        print(f"Error checking Tika server: {e}")
    
    # Check Autopsy installation
    try:
        result = subprocess.run(["which", "autopsy"], capture_output=True, text=True)
        if result.returncode == 0:
            tools["autopsy"] = {
                "path": result.stdout.strip()
            }
    except Exception as e:
        print(f"Error checking Autopsy: {e}")
    
    return tools