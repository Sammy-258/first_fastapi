from pydantic import BaseModel
from typing import Optional

# This schema defines what a user MUST send to create a book
class BookCreate(BaseModel):
    title: str
    author: str
    description: Optional[str] = None

# This schema defines what we will return to the user.
# It includes the ID that the database generated.
class Book(BaseModel):
    id: int
    title: str
    author: str

    # This is magic! It tells Pydantic: "Even though you are 
    # a Pydantic model, you are allowed to read data from 
    # the SQLAlchemy model in models.py"
    # Important for Pydantic v2
    model_config = {"from_attributes": True}

