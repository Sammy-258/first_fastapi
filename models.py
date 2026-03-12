from sqlalchemy import Column, Integer, String, Text
from database import Base

# This class defines how our "books" table will look in MySQL
class Book(Base):
    __tablename__ = "books"

    # id is our "primary key" (unique ID), and it will auto-count (1, 2, 3...)
    id = Column(Integer, primary_key=True, index=True)
    
    # We define the types of each column (String, Text, etc.)
    title = Column(String(255), nullable=False)
    author = Column(String(255), nullable=False)
