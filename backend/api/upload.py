from fastapi import APIRouter, UploadFile, File # type: ignore
import pandas as pd # type: ignore
import os

router = APIRouter()

UPLOAD_FOLDER = "uploads"

os.makedirs(UPLOAD_FOLDER, exist_ok=True)


@router.post("/upload")
async def upload_dataset(file: UploadFile = File(...)):

    file_path = os.path.join(
        UPLOAD_FOLDER,
        file.filename
    )
    for f in os.listdir(UPLOAD_FOLDER):
        os.remove(os.path.join(UPLOAD_FOLDER, f))
    with open(file_path, "wb") as buffer:

        buffer.write(await file.read())

    return {

        "success": True,

        "filename": file.filename,

        "message": "Dataset uploaded successfully."

    }