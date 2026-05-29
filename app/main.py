from fastapi import FastAPI

app = FastAPI(title="Job Hunt Agent")


@app.get("/")
async def root():
    return {"message": "Job Hunt Agent Running"}
