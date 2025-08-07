from fastapi import UploadFile
import os
from app.config import settings

def save_upload(file: UploadFile, token: str) -> str:
    upload_path = os.path.join(settings.UPLOAD_DIR, f"{token}.pdf")
    with open(upload_path, 'wb') as f:
        f.write(file.file.read())
    return upload_path