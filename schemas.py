from pydantic import BaseModel, Field, ConfigDict

class BookCreate(BaseModel):
    title: str = Field(..., min_length=1)
    author: str = Field(..., min_length=1)
    category: str = Field(..., min_length=1)
    price: float = Field(..., gt=0)
    borrow_count: int = Field(default=0, ge=0)
    available_quantity: int = Field(default=0, ge=0)

class BookUpdate(BaseModel):
    title: str = Field(..., min_length=1)
    author: str = Field(..., min_length=1)
    category: str = Field(..., min_length=1)
    price: float = Field(..., gt=0)
    borrow_count: int = Field(..., ge=0)
    available_quantity: int = Field(..., ge=0)

class BookResponse(BaseModel):
    id: int
    title: str
    author: str
    category: str
    price: float
    borrow_count: int
    available_quantity: int

    model_config = ConfigDict(from_attributes=True)