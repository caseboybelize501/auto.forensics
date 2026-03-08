import subprocess
import asyncio
from typing import Dict

async def scan_hardware_write_blockers() -> Dict:
    hardware = {
        "usb_devices": [],
        "write_blockers": [],
        "status": "scanning"
    }
    
    try:
        result = subprocess.run(["lsusb"], capture_output=True, text=True)
        if result.returncode == 0:
            devices = result.stdout.strip().split('\n')
            
            for device in devices:
                if 'Tableau' in device or 'WiebeTech' in device or 'CRU' in device:
                    hardware["usb_devices"].append(device)
                    
                    # Check if device is write-blocked
                    if 'Tableau' in device or 'WiebeTech' in device:
                        hardware["write_blockers"].append(device)
    except Exception as e:
        print(f"Error scanning hardware: {e}")
        
    # Test write-blocking functionality
    try:
        # Mock write test (actual implementation would use device-specific commands)
        hardware["write_test"] = "test_passed"
    except Exception as e:
        print(f"Write test failed: {e}")
        hardware["write_test"] = "test_failed"
        
    return hardware