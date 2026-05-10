from app.models.document import DocumentCreate, DocumentResponse
import uuid

class DocumentService:
    def __init__(self):
        self.document = {}


    def create_document(self, document: DocumentCreate) -> DocumentResponse:
        document_id = str(uuid.uuid4())
        new_document = DocumentResponse(
            id=document_id,
            title=document.title,
            content=document.content,

    )
        self.document[document_id] = new_document
        return new_document

    def get_all_documents(self)-> list:
        return list(self.document.values())

    def get_document(self, document_id: str) -> DocumentResponse:
        return self.document.get(document_id)