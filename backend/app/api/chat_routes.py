from fastapi import APIRouter
from pydantic import BaseModel
from fastapi.responses import StreamingResponse
from app.services.rag_service import rag_stream

router = APIRouter()

class ChatRequest(BaseModel):
    message: str
    session_id: str


@router.post("/chat")
async def chat(req: ChatRequest):
    return {"response": f"You said: {req.message}"}

@router.post("/chat-stream")
async def chat_stream(req: ChatRequest):

    def generator():
        for token in rag_stream(req.message,req.session_id):
            yield f"data: {token}\n\n"
    
    return StreamingResponse(generator(), media_type="text/event-stream")