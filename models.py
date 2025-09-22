from sqlalchemy import Column,Integer,String,Text,DateTime
from datetime import datetime #timestamp for each note
from database import Base


class Note(Base):#by inheriting base SQLAlchemy knows the class represents form the DB table
    __tablename__ = "notes"
    id = Column(Integer,primary_key=True,index=True)
    title = Column(String,index= True)
    content = Column(Text)
    timestamp = Column(DateTime,default=datetime.utcnow)