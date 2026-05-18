import uuid
from app.db.mongodb import get_db
from app.models.document import DocumentCreate, DocumentResponse
from app.services.base_repository import BaseRepository


class MongoDocumentRepository(BaseRepository):

    async def create(self, document: DocumentCreate) -> DocumentResponse:
        collection = get_db()["documents"]
        document_id = str(uuid.uuid4())
        new_document = DocumentResponse(
            id=document_id,
            title=document.title,
            content=document.content
        )
        await collection.insert_one(new_document.model_dump())
        return new_document

    async def get_all(self) -> list:
        collection = get_db()["documents"]
        documents = await collection.find(
            {}, {"_id": 0}
        ).to_list(length=100)
        return [DocumentResponse(**doc) for doc in documents]

    async def get_by_id(self, document_id: str) -> DocumentResponse:
        collection = get_db()["documents"]
        doc = await collection.find_one(
            {"id": document_id}, {"_id": 0}
        )
        if doc:
            return DocumentResponse(**doc)
        return None

    async def delete(self, document_id: str) -> bool:
        collection = get_db()["documents"]
        result = await collection.delete_one({"id": document_id})
        return result.deleted_count > 0