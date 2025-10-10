from fastapi import APIRouter, UploadFile, File
from services.pdf_service import PdfService

router = APIRouter(prefix="/pdf", tags=["PDF"])
pdf_service = PdfService()

@router.post("/upload")
async def upload_pdf(file: UploadFile = File(...)):
    file_bytes = await file.read()
    json_result = pdf_service.extract_to_json(file_bytes)
    return {"resultado": json_result}
