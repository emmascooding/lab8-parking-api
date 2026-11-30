from fastapi import FastAPI
from pydantic import BaseModel, Field
from app.parking import ParkingFeeCalculator

app = FastAPI(title="Parking Fee API")
calc = ParkingFeeCalculator()

class FeeRequest(BaseModel):
    minutes: int = Field(ge=0, le=1440)

class FeeResponse(BaseModel):
    minutes: int
    fee: int

@app.get("/health")
def health():
    return {"status": "ok"}

@app.post("/fee", response_model=FeeResponse)
def compute_fee(request: FeeRequest):
    return FeeResponse(minutes=request.minutes, fee=calc.fee(request.minutes))
