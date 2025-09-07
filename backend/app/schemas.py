from pydantic import BaseModel
from typing import Optional
from datetime import datetime


class LoginIn(BaseModel):
    phone: str


class LoginOut(BaseModel):
    guardian_id: int
    name: str


class StudentOut(BaseModel):
    id: int
    name: str

    class Config:
        orm_mode = True


class RequestPickupIn(BaseModel):
    student_id: int
    eta_minutes: int
    note: Optional[str] = ""


class PickupOut(BaseModel):
    id: int
    student_id: int
    guardian_id: int
    status: str
    pin_code: str
    qr_token: str
    created_at: datetime

    class Config:
        orm_mode = True


class ApprovalIn(BaseModel):
    decision: str  # APPROVE / REJECT
    reason: Optional[str] = ""
