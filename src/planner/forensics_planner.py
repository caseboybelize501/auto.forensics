import asyncio
from typing import Dict, List

async def create_planner() -> Dict:
    planner = {
        "name": "ForensicsPlanner",
        "version": "1.0.0",
        "agents": [
            "IngestAgent",
            "MetadataAgent",
            "StructureAgent",
            "ContentAgent",
            "ReportAgent",
            "LearnAgent"
        ],
        "inference_config": {
            "temperature": 0.3,
            "top_p": 0.9,
            "max_tokens": 2048
        },
        "agent_configs": {
            "IngestAgent": {"temperature": 0.2},
            "MetadataAgent": {"temperature": 0.15},
            "StructureAgent": {"temperature": 0.2},
            "ContentAgent": {"temperature": 0.15},
            "ReportAgent": {"temperature": 0.1},
            "LearnAgent": {"temperature": 0.5}
        }
    }
    
    return planner