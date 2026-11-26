from fastapi import APIRouter, Depends, HTTPException
from sqlalchemy.orm import Session
from app import models, schemas
from app.auth import get_current_user
from app.database import get_db

router = APIRouter()

@router.get("/notes", response_model=list[schemas.NoteResponse])
def get_notes(db: Session = Depends(get_db), current_user: models.User = Depends(get_current_user)):
    notes = db.query(models.Note).filter(models.Note.owner_id == current_user.id).all()
    return notes

@router.get("/notes/{note_id}", response_model=schemas.NoteResponse)
def get_note(note_id: int, db: Session = Depends(get_db), current_user: models.User = Depends(get_current_user)):
    note = db.query(models.Note).filter(models.Note.id == note_id).first()
    if note.owner_id != current_user.id:
        raise HTTPException(status_code=403, detail="You can't view your own note")
    if not note:
        raise HTTPException(status_code=404, detail="Note not found")
    return note

@router.post("/notes", response_model=schemas.NoteResponse)
def create_note(note: schemas.NoteCreate, db: Session = Depends(get_db), current_user: models.User = Depends(get_current_user)):
    if note.category_id is not None:
        category = db.query(models.Category).filter(models.Category.id == note.category_id).first()
        if not category:
            raise HTTPException(status_code=404, detail="Category not found")
        new_note = models.Note(title=note.title, category_id=note.category_id, owner_id=current_user.id)
        db.add(new_note)
        db.commit()
        db.refresh(new_note)
        return new_note

@router.patch("/notes/{note_id}", response_model=schemas.NoteResponse)
def update_note(note_id: int, note_update: schemas.NoteUpdate, db: Session = Depends(get_db), current_user: models.User = Depends(get_current_user)):
    note = db.query(models.Note).filter(models.Note.id == note_id).first()
    if note.owner_id != current_user.id:
        raise HTTPException(status_code=403, detail="You can't update your own note")
    if not note:
        raise HTTPException(status_code=404, detail="Note not found")

    update_data = note_update.model_dump(exclude_unset=True)
    if 'title' in update_data and update_data['title'] is None:
        raise HTTPException(status_code=400, detail="Title cannot be None")
    if 'category_id' in update_data and update_data['category_id'] is not None:
        category = db.query(models.Category).filter(models.Category.id == update_data['category_id']).first()
        if not category:
            raise HTTPException(status_code=404, detail="Category not found")

        for key, value in update_data.items():
            setattr(note, key, value)
        db.commit()
        db.refresh(note)
        return note

@router.delete("/notes/{note_id}", status_code=204)
def delete_note(note_id: int, db: Session = Depends(get_db), current_user: models.User = Depends(get_current_user)):
    note = db.query(models.Note).filter(models.Note.id == note_id).first()
    if note.owner_id != current_user.id:
        raise HTTPException(status_code=403, detail="You can't delete your own note")
    if not note:
        raise HTTPException(status_code=404, detail="Note not found")
    db.delete(note)
    db.commit()
    return None