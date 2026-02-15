from fastapi import FastAPI, UploadFile, File
from pydantic import BaseModel
from typing import List
import uuid

app = FastAPI()

# Temporary "database"
items_db = []

class Item(BaseModel):
    title: str
    material: str
    confidence: float
    estimated_price: float

@app.get("/")
def home():
    return {"message": "EcoLoop backend running ✅"}

@app.post("/predict")
async def predict(file: UploadFile = File(...)):
    # Dummy AI output (replace later with real YOLO)
    return {
        "material": "metal",
        "confidence": 0.87,
        "estimated_price": 50,
        "filename": file.filename
    }

@app.post("/list-item")
def list_item(item: Item):
    item_id = str(uuid.uuid4())
    new_item = {"id": item_id, **item.dict()}
    items_db.append(new_item)
    return {"status": "listed ✅", "item": new_item}

@app.get("/items")
def get_items():
    return items_db
