from fastapi import APIRouter, HTTPException
from pydantic import BaseModel
from agent import nego_agent 

router = APIRouter(prefix="/agent", tags=["Agent"])

class ChatRequest(BaseModel):
    message: str

@router.post("/chat")
async def chat_with_agent(request: ChatRequest):
    try:
        # --- HARDCODED VENDOR FOR TESTING ---
        MY_VENDOR_ID = "2ef8927e-d93c-46bb-a7a8-e6659e47c695"
        
        config = {"configurable": {"thread_id": MY_VENDOR_ID}}
        
        # --- THE ANTI-HALLUCINATION PROMPT ---
        contextual_message = (
            f"[SYSTEM INSTRUCTIONS]\n"
            f"1. You are talking to vendor_id: {MY_VENDOR_ID}. ALWAYS pass this exact ID to your tools.\n"
            f"2. DO NOT apologize or explain your thought process.\n"
            f"3. If updating or deleting a product by name, ALWAYS run get_vendor_products FIRST to find the ID.\n"
            f"4. NEVER create a new product if the user asks to modify an existing one.\n"
            f"5. CRITICAL: When a tool requires a product_id, you MUST pass the real UUID (e.g., '123e4567-e89b...'). NEVER use placeholder text.\n\n"
            f"User says: {request.message}"
        )
        
        result = await nego_agent.ainvoke(
            {"messages": [("user", contextual_message)]},
            config=config
        )
        
        return {
            "status": "success",
            "reply": result["messages"][-1].content
        }
        
    except Exception as e:
        raise HTTPException(status_code=500, detail=str(e))