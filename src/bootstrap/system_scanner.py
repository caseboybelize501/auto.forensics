import asyncio
from src.bootstrap.forensics_scanner import scan_forensics_tools
from src.bootstrap.reference_scanner import scan_reference_databases
from src.bootstrap.custody_scanner import scan_chain_of_custody
from src.bootstrap.hardware_scanner import scan_hardware_write_blockers
from src.bootstrap.system_profile import create_profile

async def bootstrap_system():
    print("Starting system bootstrap...")
    
    # Phase 1: Forensics toolchain scan
    toolchain = await scan_forensics_tools()
    
    # Phase 2: Reference databases scan
    references = await scan_reference_databases()
    
    # Phase 3: Chain-of-custody scan
    custody = await scan_chain_of_custody()
    
    # Phase 4: Hardware write blockers scan
    hardware = await scan_hardware_write_blockers()
    
    # Create system profile
    profile = await create_profile(toolchain, references, custody, hardware)
    
    print("System bootstrap completed successfully.")
    return profile