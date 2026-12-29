from datetime import datetime, timezone
from typing import Literal

from fastapi import FastAPI
from pydantic import BaseModel

app = FastAPI(
    title="Python Backend Course",
    version="1.0.0",
)

class HealthResponse(BaseModel):
    status: Literal["ok"]
    service: str
    timestamp: datetime
    
class HealthResponse1(BaseModel):
    application: str
    language: str
    version: str

@app.get("/health", response_model=HealthResponse)
async def health_check() -> HealthResponse:
    return HealthResponse(
        status="ok",
        service="python-backend",
        timestamp=datetime.now(timezone.utc),
    )
    
    
@app.get("/info",response_model=HealthResponse1)
async def health_check1() -> HealthResponse1:
  return HealthResponse1(
      
        application= "Python Backend",
        language= "Python",
         version= "3.13",
  
  )