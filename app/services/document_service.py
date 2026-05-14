import uuid
from typing import List
from app.db.mongodb import get_db
from app.models.document import DocumentCreate, DocumentResponse



class DocumentService:


    async def create_document(self, document: DocumentCreate) -> DocumentResponse:
        collection = get_db()['documents']
        document_id = str(uuid.uuid4())
        new_document = DocumentResponse(
            id=document_id,
            title=document.title,
            content=document.content,
        )
        await collection.insert_one(new_document.model_dump())
        return new_document


    # Get all the Document form the mongodb
    async def get_all_documents(self) -> List:
        collection = get_db()['documents']
        documents = await collection.find().to_list()
        return [DocumentResponse(**doc) for doc in documents]


    # Retrieve the Document from the db by Document ID
    async def get_document(self, document_id: str) -> DocumentResponse:
        collection = get_db()['documents']
        doc = await collection.find_one({'id': document_id}, {"_id": 0})
        if doc:
            return DocumentResponse(**doc)
        return None