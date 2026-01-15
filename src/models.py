from sqlalchemy import Column, Integer, String, Date,ForignKey

from .database import Base

class User(Base):
    __tablename__ = "users"
    id = Column(Integer, primary_key=True, index=True)
    name = Column(String)
    email = Column(String, unique=True, index=True)
    password = Column(String)
    user_name = Column(String, unique=True, index=True)

class Expense(Base):
    __tablename__ = "expenses"
    id = Column(Integer, primary_key=True, index=True)
    user_id = Column(Integer, ForignKey("users.id"))
    amount = Column(Integer)
    category = Column(String)
    notes = Column(String)
    reciept_image = Column(String)


    


