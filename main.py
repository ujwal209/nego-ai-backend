import os
from fastapi import FastAPI
from controllers import auth, chat

# Initialize FastAPI
app = FastAPI(
    title="Nego AI Core API",
    description="Backend for the Nego AI Agent"
)

# Plug in the controllers
app.include_router(auth.router)
app.include_router(chat.router)

# 1. Health Check (Crucial for Render to mark the app as "Live")
@app.get("/", tags=["Health"])
@app.get("/ping", tags=["Health"])
def health_check():
    return {
        "status": "awake", 
        "message": "Nego AI is online, bro.",
        "environment": os.getenv("RENDER", "local")
    }

# 2. Production Port Binding
# We use the Start Command on Render to trigger uvicorn.
# This block is only for local 'python main.py' testing.
if __name__ == "__main__":
    import uvicorn
    # Render sets the $PORT environment variable automatically
    port = int(os.environ.get("PORT", 8000))
    uvicorn.run("main:app", host="0.0.0.0", port=port, reload=True)