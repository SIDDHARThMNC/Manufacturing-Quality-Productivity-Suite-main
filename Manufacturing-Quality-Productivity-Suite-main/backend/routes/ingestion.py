"""Data ingestion routes."""
from fastapi import APIRouter, UploadFile, File, HTTPException
from typing import List
import pandas as pd
import logging

router = APIRouter(prefix="/api/ingestion", tags=["Data Ingestion"])
logger = logging.getLogger(__name__)


@router.post("/upload-csv")
async def upload_csv(file: UploadFile = File(...)):
    """
    Upload and ingest CSV data.
    
    Args:
        file: CSV file
    
    Returns:
        Ingestion status
    """
    try:
        contents = await file.read()
        df = pd.read_csv(io.BytesIO(contents))
        
        return {
            'status': 'success',
            'message': f'Ingested {len(df)} records',
            'filename': file.filename,
            'records': len(df),
            'columns': df.columns.tolist()
        }
    except Exception as e:
        logger.error(f"Error uploading file: {str(e)}")
        raise HTTPException(status_code=400, detail=str(e))


@router.post("/batch-ingest")
async def batch_ingest(data: List[dict]):
    """
    Batch ingest production data.
    
    Args:
        data: List of production records
    
    Returns:
        Ingestion confirmation
    """
    try:
        logger.info(f"Ingesting {len(data)} records")
        
        return {
            'status': 'success',
            'records_ingested': len(data),
            'timestamp': pd.Timestamp.now().isoformat()
        }
    except Exception as e:
        logger.error(f"Error in batch ingest: {str(e)}")
        raise HTTPException(status_code=400, detail=str(e))


@router.get("/status")
async def ingestion_status():
    """Get ingestion status."""
    return {
        'status': 'operational',
        'service': 'Data Ingestion',
        'version': '1.0.0'
    }
