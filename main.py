from fastapi import FastAPI,Depends,HTTPException
from sqlalchemy.orm import Session
import models
import schemas
import database

models.Base.metadata.create_all(bind=database.engine) #

app = FastAPI() #creates fast api application

def get_db():
    db = database.SessionLocal()
    try:
        yield db
    finally:
        db.close()

@app.get("/")
def home():
    return {"message" : "Welcome to notes API"}

@app.post("/notes/",response_model=schemas.NoteOut)
def create_note(note:schemas.NoteCreate,db:Session=Depends(get_db)):
    db_note = models.Note(title = note.title,content = note.content)
    db.add(db_note)
    db.commit()
    db.refresh(db_note)
    return db_note

@app.get("/notes/",response_model=list[schemas.NoteOut])
def read_notes(db : Session = Depends(get_db)):
    return db.query(models.Note).all()

@app.get("/notes/{note_id}",response_model=schemas.NoteOut)
def read_note(note_id:int,db:Session= Depends(get_db)):
    note = db.query(models.Note).filter(models.Note.id==note_id).first()
    if not note:
        raise HTTPException(status_code=404,detail="note not found")
    return note

@app.put("/notes/{note_id}",response_model=schemas.NoteOut)
def update_note(note_id:int,updated_note:schemas.NoteCreate,db:Session=Depends(get_db)):
    note = db.query(models.Note).filter(models.Note.id == note_id).first()
    if not note:
        raise HTTPException(status_code=404,detail="note not found")
    note.title = updated_note.title
    note.content = updated_note.content
    db.commit()
    db.refresh(note)
    return note

@app.delete("/notes/{note_id}")
def delete_note(note_id:int,db:Session=Depends(get_db)):
    note = db.query(models.Note).filter(models.Note.id == note_id).first()
    if not note:
        raise HTTPException(status_code=404,detail="note not found")
    
    db.delete(note)
    db.commit()
    return {"message": f"note {note_id} deleted successfully"}