# Autonomous Document Forensics Jarvis

A self-learning digital forensics system that analyzes document provenance, detects forgery indicators, validates chain-of-custody, and builds a library of manipulation techniques.

## Features

- Metadata analysis and validation
- Format specification violation detection
- Content authenticity checks
- Self-learning forensic memory
- 10-stage hardware validation cycles

## Architecture

- Orchestrator: FastAPI + asyncio
- Agents: Ingest, Metadata, Structure, Content, Report, Learn
- Memory: ChromaDB (forgery patterns), Neo4j (technique graph)
- Tools: ExifTool, pdf-parser, oletools, Tika, Autopsy

## Installation

```bash
# Build and run
sudo docker-compose up --build
```

## API Endpoints

- `GET /api/system/profile`
- `POST /api/evidence/ingest`
- `GET /api/memory/forgery`
- etc.