import hashlib
import os
from typing import Dict, List

async def scan_reference_databases() -> Dict:
    references = {
        "nsrl": {},
        "known_bad": {},
        "software_signatures": {}
    }
    
    # Scan NSRL database (mock implementation)
    nsrl_files = ["nsrl_rds_2.0.0.txt"]
    for file in nsrl_files:
        if os.path.exists(f"data/{file}"):
            with open(f"data/{file}") as f:
                content = f.read()
                hash = hashlib.sha256(content.encode()).hexdigest()
                references["nsrl"][file] = {
                    "hash": hash,
                    "size": os.path.getsize(f"data/{file}")
                }
    
    # Scan known bad files
    bad_files = ["malware_hashes.txt"]
    for file in bad_files:
        if os.path.exists(f"data/{file}"):
            with open(f"data/{file}") as f:
                content = f.read()
                hash = hashlib.sha256(content.encode()).hexdigest()
                references["known_bad"][file] = hash
    
    # Scan software signatures
    signature_files = ["known_good_installer_hashes.txt"]
    for file in signature_files:
        if os.path.exists(f"data/{file}"):
            with open(f"data/{file}") as f:
                content = f.read()
                hash = hashlib.sha256(content.encode()).hexdigest()
                references["software_signatures"][file] = hash
    
    return references