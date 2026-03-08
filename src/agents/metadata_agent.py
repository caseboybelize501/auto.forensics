import subprocess
import json
import os
from typing import Dict, List

async def extract_metadata(evidence_id: str) -> Dict:
    try:
        with open("data/system_profile.json") as f:
            system_profile = json.load(f)
    except FileNotFoundError:
        raise Exception("System profile not found")
    
    # Get document path
    with open(f"data/evidence/{evidence_id}.json") as f:
        evidence = json.load(f)
        document_path = evidence["path"]
    
    metadata = {
        "document": evidence_id,
        "exif": {},
        "xmp": {},
        "document_properties": {},
        "timestamps": {},
        "software_id": {}
    }
    
    # Run ExifTool on document
    try:
        result = subprocess.run([
            "exiftool", 
            "-json", 
            document_path
        ], capture_output=True, text=True)
        if result.returncode == 0:
            exif_data = json.loads(result.stdout)
            metadata["exif"] = exif_data[0] if exif_data else {}
    except Exception as e:
        print(f"Error extracting Exif metadata: {e}")
    
    # Add timestamp validation
    try:
        result = subprocess.run([
            "exiftool", 
            "-s", 
            "-d", 
            "%Y:%m:%d %H:%M:%S",
            "-createdate",
            document_path
        ], capture_output=True, text=True)
        if result.returncode == 0:
            metadata["timestamps"]["creation"] = result.stdout.strip()
    except Exception as e:
        print(f"Error extracting timestamps: {e}")
    
    # Validate against known patterns
    validation = validate_metadata(metadata, system_profile)
    metadata["validation"] = validation
    
    return metadata