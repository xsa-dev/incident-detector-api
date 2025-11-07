from fastapi import APIRouter, Depends, HTTPException
from sqlalchemy.orm import Session
from .. import crud, models, schemas
from ..database import get_db
from typing import List

router = APIRouter()

@router.post("/incidents/", response_model=schemas.Incident)
def create_incident(incident: schemas.IncidentCreate, db: Session = Depends(get_db)):
    return crud.create_incident(db=db, incident=incident)

@router.get("/incidents/", response_model=List[schemas.Incident])
def read_incidents(status: Optional[str] = None, db: Session = Depends(get_db)):
    incidents = crud.get_incidents(db, status=status)
    return incidents

@router.put("/incidents/{incident_id}", response_model=schemas.Incident)
def update_incident_status(incident_id: int, status: str, db: Session = Depends(get_db)):
    incident = crud.update_incident_status(db, incident_id=incident_id, status=status)
    if incident is None:
        raise HTTPException(status_code=404, detail="Incident not found")
    return incident