from pydantic import BaseModel, Field

class HealthPayload(BaseModel):
    temperature_f: float = Field(..., example=102.5)
    heart_rate: float = Field(..., example=70.0)
    milk_drop_percentage: float = Field(..., example=15.0)
    appetite_loss: bool = Field(..., example=True)

class YieldPayload(BaseModel):
    breed: str = Field(..., example="Holstein")
    feed_quality_score: float = Field(..., example=88.5)
    ambient_temperature: float = Field(..., example=28.0)
    lactation_cycle: int = Field(..., example=2)