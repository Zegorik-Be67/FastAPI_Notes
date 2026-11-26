from typing import Optional
from pydantic import BaseModel, Field


# Токен
class Token(BaseModel):
    access_token: str
    token_type: str


# Пользователи
class UserCreate(BaseModel):
    username: str
    password: str

class UserResponse(BaseModel):
    id: int
    username: str
    class Config:
        from_attributes = True


# Категории
class CategoryCreate(BaseModel):
    name: str

class CategoryResponse(BaseModel):
    id: int
    name: str

class CategoryUpdate(BaseModel):
    name: Optional[str] = None
    class Config:
        from_attributes = True


# Записи
class CategoryShort(BaseModel):
    name: str
    class Config:
        from_attributes = True

class UserShort(BaseModel):
    username: str
    class Config:
        from_attributes = True

class NoteCreate(BaseModel):
    title: str
    category_id: int | None = Field(default=None, examples=[None])
    class Config:
        from_attributes = True

class NoteResponse(BaseModel):
    id: int
    title: str
    owner: UserShort
    category: Optional[CategoryShort] = None
    class Config:
        from_attributes = True

class NoteUpdate(BaseModel):
    title: Optional[str] = None
    category_id: Optional[int] = None
    class Config:
        from_attributes = True