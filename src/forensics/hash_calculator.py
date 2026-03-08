import hashlib
import os
from typing import Dict, List

async def calculate_document_hash(file_path: str) -> str:
    """Calculate SHA256 hash of a document."""
    with open(file_path, 'rb') as f:
        return hashlib.sha256(f.read()).hexdigest()

async def calculate_metadata_hash(metadata: Dict) -> str:
    """Calculate hash of metadata structure."""
    metadata_str = json.dumps(metadata, sort_keys=True).encode()
    return hashlib.sha256(metadata_str).hexdigest()

async def calculate_artifact_hash(artifact_data: Dict) -> str:
    """Calculate hash of artifact pattern."""
    artifact_str = json.dumps(artifact_data, sort_keys=True).encode()
    return hashlib.sha256(artifact_str).hexdigest()

async def verify_document_integrity(file_path: str, expected_hash: str) -> bool:
    """Verify document integrity against expected hash."""
    actual_hash = await calculate_document_hash(file_path)
    return actual_hash == expected_hash

async def generate_dedup_key(format_type: str, version: str, schema_hash: str) -> str:
    """Generate deduplication key for metadata schema."""
    key = f"{format_type}:{version}:{schema_hash}"
    return hashlib.sha256(key.encode()).hexdigest()