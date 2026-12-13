from fastapi import FastAPI

app = FastAPI(
    title="InfluenceOS API",
    description="Multi-tenant influencer marketing platform",
    version="1.0.0",
)

@app.get('/')
async def root():
    return {"message": "Welcome to the InfluenceOS API!","status": "running",}


@app.get('/health')
async def health_check():
    return {"status": "healthy","service": "influence-os-api",}
