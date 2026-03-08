import hashlib
import os
import json
from typing import Dict, Set

class DedupRegistry:
    def __init__(self):
        self.registry = {
            "documents": set(),
            "metadata_schemas": set(),
            "artifact_patterns": set(),
            "model_files": set()
        }
        self.load_registry()
    
    def register_document(self, path: str):
        with open(path, 'rb') as f:
            content = f.read()
            hash = hashlib.sha256(content).hexdigest()
            self.registry["documents"].add(hash)
            return hash
    
    def register_metadata_schema(self, format_type: str, version: str, schema_hash: str):
        key = f"{format_type}:{version}:{schema_hash}"
        self.registry["metadata_schemas"].add(key)
        return key
    
    def register_artifact_pattern(self, pattern_hash: str):
        self.registry["artifact_patterns"].add(pattern_hash)
        return pattern_hash
    
    def register_model_file(self, file_path: str):
        with open(file_path, 'rb') as f:
            content = f.read()
            hash = hashlib.sha256(content).hexdigest()
            self.registry["model_files"].add(hash)
            return hash
    
    def is_duplicate(self, hash_value: str, registry_type: str) -> bool:
        return hash_value in self.registry[registry_type]
    
    def save_registry(self):
        # Save to disk
        pass
    
    def load_registry(self):
        # Load from disk
        pass