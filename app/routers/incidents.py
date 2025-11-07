from fastapi import APIRouter, Depends, HTTPException
from sqlalchemy.orm import Session
from ..crud import create_incident as crud_create_incident, get_incidents as crud_get_incidents, update_incident_status as crud_update_incident_status
from ..schemas import IncidentCreate, Incident
from ..database import get_db
from typing import List, Optional

router = APIRouter()

@router.post("/incidents/", response_model=Incident)
def create_incident(incident: IncidentCreate, db: Session = Depends(get_db)):
    return crud_create_incident(db=db, incident=incident)

@router.get("/incidents/", response_model=List[Incident])
def read_incidents(status: Optional[str] = None, db: Session = Depends(get_db)):
    incidents = crud_get_incidents(db, status=status)
    return incidents

@router.put("/incidents/{incident_id}", response_model=Incident)
def update_incident_status(incident_id: int, status: str, db: Session = Depends(get_db)):
    incident = crud_update_incident_status(db, incident_id=incident_id, status=status)
    if incident is None:
        raise HTTPException(status_code=404, detail="Incident not found")
    return incident