from fastapi import APIRouter, HTTPException
from app.models.document import DocumentCreate, DocumentResponse
from app.services.document_service import DocumentService

router = APIRouter(prefix="/documents", tags=["documents"])

# create one instance of the service
document_service = DocumentService()


@router.post("/", response_model=DocumentResponse)
async def create_document(document: DocumentCreate):
    return await document_service.create_document(document)


@router.get("/", response_model=list[DocumentResponse])
async def get_documents():
    return await document_service.get_all_documents()


# This endpoint is used to get doc by id from the mongodb
@router.get("/{document_id}", response_model=DocumentResponse)
async def get_document(document_id: str):
    document = await document_service.get_document(document_id)
    if document is None:
        raise HTTPException(status_code=404, detail="Document not found")
    return document