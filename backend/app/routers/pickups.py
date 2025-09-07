from fastapi import APIRouter, Depends, HTTPException
from sqlalchemy.orm import Session
from ..database import get_db
from .. import models
from ..schemas import RequestPickupIn, PickupOut, ApprovalIn, StudentOut
import secrets

router = APIRouter(prefix="/pickups", tags=["pickups"])

@router.get("/students", response_model=list[StudentOut])
def list_students(guardian_id: int, db: Session = Depends(get_db)):
    rows = (
        db.query(models.Student)
        .join(models.StudentGuardian, models.Student.id == models.StudentGuardian.student_id)
        .filter(
            models.StudentGuardian.guardian_id == guardian_id,
            models.StudentGuardian.active == True
        )
        .all()
    )
    return rows

@router.post("", response_model=PickupOut)
def create_pickup(data: RequestPickupIn, guardian_id: int, db: Session = Depends(get_db)):
    if data.eta_minutes < 20:
        raise HTTPException(status_code=400, detail="ETA must be >= 20 minutes")

    link = (
        db.query(models.StudentGuardian)
        .filter(
            models.StudentGuardian.guardian_id == guardian_id,
            models.StudentGuardian.student_id == data.student_id,
            models.StudentGuardian.active == True
        )
        .first()
    )
    if not link:
        raise HTTPException(status_code=403, detail="Guardian not authorized for this student")

    pin = secrets.token_hex(2).upper()   # 4 chars
    qr  = secrets.token_urlsafe(16)

    pr = models.PickupRequest(
        student_id=data.student_id,
        guardian_id=guardian_id,
        eta_minutes=data.eta_minutes,
        note=data.note or "",
        pin_code=pin,
        qr_token=qr,
        status=models.PickupStatus.PEND_SECRETARIA,
    )
    db.add(pr)
    db.commit()
    db.refresh(pr)
    return pr

@router.get("/{request_id}", response_model=PickupOut)
def get_pickup(request_id: int, db: Session = Depends(get_db)):
    pr = db.query(models.PickupRequest).get(request_id)
    if not pr:
        raise HTTPException(status_code=404, detail="Not found")
    return pr

@router.post("/{request_id}/approve/secretaria", response_model=PickupOut)
def approve_secretaria(request_id: int, body: ApprovalIn, db: Session = Depends(get_db)):
    pr = db.query(models.PickupRequest).get(request_id)
    if not pr:
        raise HTTPException(status_code=404, detail="Not found")

    if body.decision == "APPROVE":
        pr.status = models.PickupStatus.PEND_DIRECAO
    else:
        pr.status = models.PickupStatus.RECUSADA

    db.add(models.Approval(
        request_id=request_id,
        approver_role=models.RoleEnum.SECRETARIA,
        decision=body.decision,
        reason=body.reason or ""
    ))
    db.commit()
    db.refresh(pr)
    return pr

@router.post("/{request_id}/approve/direcao", response_model=PickupOut)
def approve_direcao(request_id: int, body: ApprovalIn, db: Session = Depends(get_db)):
    pr = db.query(models.PickupRequest).get(request_id)
    if not pr:
        raise HTTPException(status_code=404, detail="Not found")

    if body.decision == "APPROVE":
        pr.status = models.PickupStatus.APROVADA
    else:
        pr.status = models.PickupStatus.RECUSADA

    db.add(models.Approval(
        request_id=request_id,
        approver_role=models.RoleEnum.DIRECAO,
        decision=body.decision,
        reason=body.reason or ""
    ))
    db.commit()
    db.refresh(pr)
    return pr
