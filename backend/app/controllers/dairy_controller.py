from fastapi import APIRouter, UploadFile, File, HTTPException
from pydantic import BaseModel

router = APIRouter()  # <-- Make sure this line is present!

class VetSearchRequest(BaseModel):
    location: str
    urgency: str = "Standard"

@router.post("/vets/nearby")
async def get_nearby_vets(payload: VetSearchRequest):
    location_db = {
        "pune": [
            {"name": "Dr. Ramesh Patil (Veterinary Surgeon)", "distance": "3.5 km", "phone": "+91 98221 12345", "availability": "Available Today"},
            {"name": "Govt. Veterinary Polyclinic", "distance": "6.0 km", "phone": "+91 020 2553 1122", "availability": "Open 24/7"}
        ],
        "nashik": [
            {"name": "Dr. Anita Deshmukh (Large Animal Specialist)", "distance": "2.1 km", "phone": "+91 94239 88776", "availability": "Available Today"},
            {"name": "Krishi Pashudhan Kendra", "distance": "5.0 km", "phone": "+91 95522 44332", "availability": "Open till 8 PM"}
        ]
    }
    
    city_key = payload.location.strip().lower()
    vets = location_db.get(city_key, [
        {"name": "Dr. Kisan Veterinary Care & Mobile Clinic", "distance": "4.2 km", "phone": "+91 97654 32109", "availability": "Available Today"},
        {"name": "District Animal Husbandry Hospital", "distance": "8.5 km", "phone": "+91 021 2345 6789", "availability": "Open 24/7"}
    ])
    
    return {
        "status": "success",
        "location": payload.location,
        "nearby_doctors": vets
    }

# Ensure your other route decorators use @router.post(...) as well