from fastapi import FastAPI

app = FastAPI(title="Enterprise Scalable API", version="1.0.0")


@app.get("/")
async def root():
    return {'status': 'Healthy'}