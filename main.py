from fastapi import FastAPI
from controllers import auth, chat

app = FastAPI(title="Nego AI Core API")

# Plug in the controllers
app.include_router(auth.router)
app.include_router(chat.router)

# A simple health check to make sure the server is alive
@app.get("/ping", tags=["Health"])
def keep_alive():
    return {"status": "awake", "message": "Server is running, bro."}

if __name__ == "__main__":
    import uvicorn
    uvicorn.run("main:app", host="0.0.0.0", port=8000, reload=True)