from pydantic import BaseModel #validation data in FastAPI
#It ensures the data coming in (requests) or going out (responses) is in the correct format.
from datetime import datetime

class NoteBase(BaseModel): #common structure for creating or sending a note
    title:str
    content:str

class NoteCreate(NoteBase):
    pass #no extra fields are added

class NoteOut(NoteBase):#For sending notes back to user (response)
    id:int
    timestamp : datetime
    #Inherits title and content from NoteBase.

class config: #FastAPI can understand SQLAlchemy objects and send them as JSON automatically.
    orm_mode = True