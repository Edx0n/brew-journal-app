from fastapi import APIRouter, HTTPException, status
from app.store import DB
from app.schemas.brew import Brew, BrewCreate
import app.store as store

router = APIRouter(prefix="/brews", tags=["brews"])

@router.get("", response_model=list[Brew])
def get_brews():
    return list(DB.values())

@router.post("", status_code=status.HTTP_201_CREATED, response_model=Brew)
def create_brew(brew: BrewCreate):
    new_id = store.NEXT_ID
    store.NEXT_ID += 1
    new_brew = {**brew.model_dump(), "id": new_id}
    DB[new_id] = new_brew
    return new_brew

@router.get("/{brew_id}", response_model=Brew)
def get_brew(brew_id: int):
    if brew_id not in DB:
        raise HTTPException(status_code=404, detail="Brew not found")
    return DB[brew_id]

@router.put("/{brew_id}", response_model=Brew)
def update_brew(brew_id: int, brew: BrewCreate):
    if brew_id not in DB:
        raise HTTPException(status_code=404, detail="Brew not found")
    updated = {**brew.model_dump(), "id": brew_id}
    DB[brew_id] = updated
    return updated

@router.delete("/{brew_id}", status_code=status.HTTP_204_NO_CONTENT)
def delete_brew(brew_id: int):
    if brew_id not in DB:
        raise HTTPException(status_code=404, detail="Brew not found")
    del DB[brew_id]
    return None