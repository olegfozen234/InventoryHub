from fastapi import FastAPI, HTTPException
from fastapi.middleware.cors import CORSMiddleware
from typing import List
from .models import Item, ItemCreate
from .database import inventory

app = FastAPI(title="InventoryHub API")

# Разрешаем запросы с фронтенда
app.add_middleware(
    CORSMiddleware,
    allow_origins=["*"],
    allow_methods=["*"],
    allow_headers=["*"]
)

@app.get("/items", response_model=List[Item])
def get_items():
    return inventory

@app.get("/items/{item_id}", response_model=Item)
def get_item(item_id: int):
    for item in inventory:
        if item["id"] == item_id:
            return item
    raise HTTPException(status_code=404, detail="Item not found")

@app.post("/items", response_model=Item)
def create_item(item: ItemCreate):
    new_id = max(i["id"] for i in inventory) + 1 if inventory else 1
    new_item = {"id": new_id, "name": item.name, "quantity": item.quantity}
    inventory.append(new_item)
    return new_item

@app.put("/items/{item_id}", response_model=Item)
def update_item(item_id: int, item: ItemCreate):
    for i in inventory:
        if i["id"] == item_id:
            i["name"] = item.name
            i["quantity"] = item.quantity
            return i
    raise HTTPException(status_code=404, detail="Item not found")

@app.delete("/items/{item_id}")
def delete_item(item_id: int):
    for i, item in enumerate(inventory):
        if item["id"] == item_id:
            inventory.pop(i)
            return {"status": "success", "message": "Item deleted"}
    raise HTTPException(status_code=404, detail="Item not found")
