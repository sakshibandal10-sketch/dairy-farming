from fastapi import FastAPI, UploadFile, File, HTTPException
from pydantic import BaseModel
import random
from PIL import Image
import io

app = FastAPI(title="Dairy AI Engine", version="1.0")

class HealthInput(BaseModel):
    temperature_f: float
    heart_rate: float
    milk_drop_percentage: float
    appetite_loss: bool

class YieldInput(BaseModel):
    breed: str
    feed_quality_score: float
    ambient_temperature: float
    lactation_cycle: int

@app.post("/analyze-feed")
async def analyze_feed(file: UploadFile = File(...)):
    """Analyzes feed or silage image quality using image processing features."""
    try:
        contents = await file.read()
        image = Image.open(io.BytesIO(contents))
        
        # Mock computer vision evaluation logic (Replace with trained PyTorch/TensorFlow model)
        # Analyzing image dimensions/color histograms as a baseline proxy feature
        width, height = image.size
        score = round(random.uniform(75.0, 98.5), 2)
        status = "Optimal Fermentation & High Quality" if score > 85 else "Sub-optimal / Risk of Spoilage"
        
        return {
            "filename": file.filename,
            "image_resolution": f"{width}x{height}",
            "feed_quality_score": score,
            "assessment": status,
            "recommendation": "Store in dry, tightly sealed container." if score > 85 else "Check moisture levels; discard spoiled sections."
        }
    except Exception as e:
        raise HTTPException(status_code=400, detail=f"Invalid image file: {str(e)}")

@app.post("/predict-disease")
async def predict_disease(data: HealthInput):
    """Predicts potential cattle disease risks based on vital signs and symptoms."""
    risk_score = (data.milk_drop_percentage * 0.4) + ((data.temperature_f - 101.5) * 15 if data.temperature_f > 101.5 else 0)
    if data.appetite_loss:
        risk_score += 25.0
    
    risk_score = max(0.0, min(100.0, risk_score))
    
    if risk_score > 65:
        risk_level = "High Risk (Immediate Veterinary Attention Recommended)"
        possible_issue = "Potential Mastitis or Bovine Respiratory Disease"
    elif risk_score > 30:
        risk_level = "Moderate Risk"
        possible_issue = "Nutritional Deficiency or Early Stage Stress"
    else:
        risk_level = "Low Risk"
        possible_issue = "Healthy"

    return {
        "disease_risk_percentage": round(risk_score, 2),
        "risk_level": risk_level,
        "preliminary_diagnosis": possible_issue,
        "preventive_suggestions": [
            "Isolate animal if fever persists",
            "Review mineral mix in current feed batch",
            "Schedule routine veterinary checkup"
        ]
    }

@app.post("/optimize-yield")
async def optimize_yield(data: YieldInput):
    """Provides milk yield predictions and feed optimization recommendations."""
    base_yield = 25.0 if data.breed.lower() == "holstein" else 18.0
    adjusted_yield = base_yield * (data.feed_quality_score / 100.0) * (1.0 - abs(data.ambient_temperature - 22) * 0.01)
    
    return {
        "predicted_daily_milk_yield_liters": round(max(5.0, adjusted_yield), 2),
        "optimization_suggestions": [
            "Increase crude protein content in evening feed by 4%",
            "Ensure continuous access to fresh clean water to prevent heat stress drop",
            "Maintain consistent milking intervals"
        ]
    }