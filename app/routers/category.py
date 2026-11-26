from fastapi import APIRouter, Depends, HTTPException
from psycopg.types import none
from sqlalchemy.orm import Session
from app import models, schemas
from app.database import get_db

router = APIRouter()

@router.get("/categories", response_model=list[schemas.CategoryResponse])
def get_categories(db: Session = Depends(get_db)):
    categories = db.query(models.Category).all()
    return categories

@router.get("/categories/{category_id}", response_model=schemas.CategoryResponse)
def get_category(category_id: int, db: Session = Depends(get_db)):
    category = db.query(models.Category).filter(models.Category.id == category_id).first()
    if not category:
        raise HTTPException(status_code=404, detail="Category not found")
    return category

@router.post("/categories", response_model=schemas.CategoryResponse)
def create_category(categories: schemas.CategoryCreate, db: Session = Depends(get_db)):
    category = models.Category(name=categories.name)
    db.add(category)
    db.commit()
    db.refresh(category)
    return category

@router.patch("/categories/{category_id}", response_model=schemas.CategoryResponse)
def patch_category(category_id: int, category_update: schemas.CategoryUpdate, db: Session = Depends(get_db)):
    category = db.query(models.Category).filter(models.Category.id == category_id).first()
    if not category:
        raise HTTPException(status_code=404, detail="Category not found")

    update_data = category_update.model_dump(exclude_unset=True)
    if not update_data:
        return category

    if 'name' in update_data and update_data['name'] is None:
        raise HTTPException(status_code=400, detail="Category name is required")

    for key, value in update_data.items():
        setattr(category, key, value)
    db.commit()
    db.refresh(category)
    return category

@router.delete("/categories/{category_id}", status_code=204)
def delete_category(category_id: int, db: Session = Depends(get_db)):
    category = db.query(models.Category).filter(models.Category.id == category_id).first()
    if not category:
        raise HTTPException(status_code=404, detail="Category not found")
    db.delete(category)
    db.commit()
    return None