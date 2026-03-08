import subprocess
import json
from typing import Dict, List

async def extract_exif_metadata(file_path: str) -> Dict:
    """Extract metadata using ExifTool."""
    try:
        result = subprocess.run([
            "exiftool", 
            "-json", 
            file_path
        ], capture_output=True, text=True)
        
        if result.returncode == 0:
            data = json.loads(result.stdout)
            return data[0] if data else {}
        else:
            return {}
    except Exception as e:
        print(f"Error extracting Exif metadata: {e}")
        return {}

async def extract_xmp_metadata(file_path: str) -> Dict:
    """Extract XMP metadata."""
    try:
        result = subprocess.run([
            "exiftool", 
            "-xmp-json", 
            file_path
        ], capture_output=True, text=True)
        
        if result.returncode == 0:
            data = json.loads(result.stdout)
            return data[0] if data else {}
        else:
            return {}
    except Exception as e:
        print(f"Error extracting XMP metadata: {e}")
        return {}

async def extract_document_properties(file_path: str) -> Dict:
    """Extract document properties."""
    properties = {
        "creation_date": "",
        "modification_date": "",
        "software": "",
        "author": ""
    }
    
    try:
        result = subprocess.run([
            "exiftool", 
            "-s", 
            "-d", 
            "%Y:%m:%d %H:%M:%S",
            "-createdate",
            file_path
        ], capture_output=True, text=True)
        
        if result.returncode == 0:
            properties["creation_date"] = result.stdout.strip()
    except Exception as e:
        print(f"Error extracting creation date: {e}")
        
    return properties