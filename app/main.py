from fastapi import FastAPI

app = FastAPI(title="Health Advice AI Platform")


@app.get("/")
async def root():
    return {"message": "Welcome to the Health Advice AI Platform API"}
