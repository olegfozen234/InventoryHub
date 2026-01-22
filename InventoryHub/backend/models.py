from pydantic import BaseModel

class Item(BaseModel):
    id: int
    name: str
    quantity: int

class ItemCreate(BaseModel):
    name: str
    quantity: int
