import os
import json
from typing import Dict, List
from src.forensics.stylometry_analyzer import analyze_stylometry

async def analyze_content(evidence_id: str) -> Dict:
    try:
        with open("data/system_profile.json") as f:
            system_profile = json.load(f)
    except FileNotFoundError:
        raise Exception("System profile not found")
    
    with open(f"data/evidence/{evidence_id}.json") as f:
        evidence = json.load(f)
        document_path = evidence["path"]
    
    content = {
        "document": evidence_id,
        "text": "",
        "stylometric_analysis": {},
        "plagiarism_detection": [],
        "backdating_indicators": []
    }
    
    # Extract text
    try:
        with open(document_path, 'r') as f:
            text = f.read()
            content["text"] = text
    except Exception as e:
        print(f"Error reading document content: {e}")
        
    # Perform stylometric analysis
    stylometry = analyze_stylometry(text)
    content["stylometric_analysis"] = stylometry
    
    # Check for plagiarism
    plagiarism = check_plagiarism(text)
    content["plagiarism_detection"] = plagiarism
    
    # Check for backdating
    backdating = detect_backdating(text)
    content["backdating_indicators"] = backdating
    
    return content


def check_plagiarism(text: str) -> List[Dict]:
    # Mock plagiarism detection
    return [
        {
            "source": "unknown",
            "similarity": 0.8,
            "context": ""
        }
    ]


def detect_backdating(text: str) -> List[Dict]:
    # Mock backdating detection
    return [
        {
            "type": "timestamp_mismatch",
            "confidence": 0.9,
            "evidence": ""
        }
    ]