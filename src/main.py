from fastapi import FastAPI
from src.bootstrap.system_scanner import bootstrap_system
from src.planner.forensics_planner import create_planner
from src.agents.ingest_agent import ingest_document
from src.agents.metadata_agent import extract_metadata
from src.agents.structure_agent import parse_structure
from src.agents.content_agent import analyze_content
from src.agents.report_agent import generate_report
from src.agents.learn_agent import learn_from_analysis

app = FastAPI(title="Autonomous Document Forensics Jarvis")

@app.on_event("startup")
async def startup_event():
    await bootstrap_system()
    await create_planner()

@app.post("/api/evidence/ingest")
async def ingest_evidence(document_path: str):
    return await ingest_document(document_path)

@app.get("/api/evidence/{evidence_id}/metadata")
async def get_metadata(evidence_id: str):
    return await extract_metadata(evidence_id)

@app.get("/api/evidence/{evidence_id}/structure")
async def get_structure(evidence_id: str):
    return await parse_structure(evidence_id)

@app.get("/api/evidence/{evidence_id}/content")
async def get_content(evidence_id: str):
    return await analyze_content(evidence_id)

@app.get("/api/memory/forgery")
async def get_forgery_patterns():
    return await learn_from_analysis()

@app.get("/health")
async def health_check():
    return {"status": "healthy"}