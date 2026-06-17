from fastapi import FastAPI

app = FastAPI(
    title =" Agentforge-Ai",
    version="1.0.0"
)

@app.get("/")
async def read_root():
    return {"Message": "Working"}