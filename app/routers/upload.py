from fastapi import APIRouter, UploadFile, File, HTTPException, BackgroundTasks
from fastapi.responses import FileResponse
from app.services.watermark_removal import remove_watermark
from app.services.pdf_parser import parse_pdf
from app.services.converter import to_excel, to_csv
from app.config import settings
from app.utils.file_utils import save_upload
from app.schemas.response_models import ProcessResponse, StatusResponse
import uuid
import os

router = APIRouter()

@router.post("/waec", response_model=ProcessResponse)
async def process_waec(
    background_tasks: BackgroundTasks,
    file: UploadFile = File(...)
):
    if not file.filename.lower().endswith(".pdf"):
        raise HTTPException(status_code=400, detail="Only PDF files are supported.")

    token = uuid.uuid4().hex
    upload_path = save_upload(file, token)

    def _process():
        clean_pdf = remove_watermark(upload_path)
        structured = parse_pdf(clean_pdf)
        to_excel(structured, token)
        to_csv(structured, token)

    background_tasks.add_task(_process)
    return ProcessResponse(task_id=token, detail="Processing started.")

@router.get("/status/{token}", response_model=StatusResponse)
async def status(token: str):
    xls = os.path.join(settings.OUTPUT_DIR, f"{token}.xls")
    csv = os.path.join(settings.OUTPUT_DIR, f"{token}.csv")
    if os.path.exists(xls) and os.path.exists(csv):
        return StatusResponse(
            xls_url=f"/upload/download/{token}.xls",
            csv_url=f"/upload/download/{token}.csv",
            status="completed"
        )
    return StatusResponse(status="processing")

@router.get("/download/{filename}")
async def download_file(filename: str):
    path = os.path.join(settings.OUTPUT_DIR, filename)
    if not os.path.exists(path):
        raise HTTPException(status_code=404, detail="File not found.")
    return FileResponse(path, media_type="application/octet-stream", filename=filename)