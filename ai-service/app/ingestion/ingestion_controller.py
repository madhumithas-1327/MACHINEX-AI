from pathlib import Path
from tempfile import NamedTemporaryFile

from fastapi import (
    APIRouter,
    File,
    Form,
    HTTPException,
    UploadFile
)

from app.ingestion.ingestion_service import IngestionService


router = APIRouter(
    prefix="/api/ingestion",
    tags=["Manual Ingestion"]
)

MAX_FILE_SIZE = 20 * 1024 * 1024


@router.post("/upload")
async def upload_manual(
    file: UploadFile = File(...),
    equipment_name: str = Form(None),
    manufacturer: str = Form(None),
    model_number: str = Form(None)
):

    if not file.filename or Path(file.filename).suffix.lower() != ".pdf":
        raise HTTPException(
            status_code=400,
            detail="Only PDF manuals are supported."
        )

    if not all([
        equipment_name,
        manufacturer,
        model_number
    ]):
        raise HTTPException(
            status_code=400,
            detail="Equipment name, manufacturer and model number are required."
        )

    temp_path = None

    try:
        content = await file.read(MAX_FILE_SIZE + 1)

        if not content:
            raise HTTPException(
                status_code=400,
                detail="Uploaded PDF is empty."
            )

        if len(content) > MAX_FILE_SIZE:
            raise HTTPException(
                status_code=413,
                detail="PDF exceeds the 20 MB upload limit."
            )

        with NamedTemporaryFile(
            delete=False,
            suffix=".pdf"
        ) as temp_file:
            temp_file.write(content)
            temp_path = temp_file.name

        result = IngestionService.process_pdf(
            temp_path,
            original_filename=Path(file.filename).name,
            equipment_name=equipment_name,
            manufacturer=manufacturer,
            model_number=model_number
        )

        return {
            "status": "success",
            "message": "Equipment-specific manual processed successfully.",
            "data": result
        }

    except HTTPException:
        raise

    except (ValueError, FileNotFoundError) as error:
        raise HTTPException(
            status_code=400,
            detail=str(error)
        )

    except Exception as error:
        print(f"Manual ingestion error: {error}")

        raise HTTPException(
            status_code=500,
            detail="Unable to process this PDF manual."
        )

    finally:
        if temp_path:
            Path(temp_path).unlink(missing_ok=True)