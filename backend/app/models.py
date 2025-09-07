from sqlalchemy import Column, Integer, String, Boolean, DateTime, ForeignKey, Enum
from sqlalchemy.orm import relationship
from datetime import datetime
import enum
from .database import Base


class RoleEnum(str, enum.Enum):
    RESPONSAVEL = "RESPONSAVEL"
    SECRETARIA = "SECRETARIA"
    DIRECAO = "DIRECAO"


class School(Base):
    __tablename__ = "schools"
    id = Column(Integer, primary_key=True, index=True)
    name = Column(String, nullable=False)


class Classroom(Base):
    __tablename__ = "classrooms"
    id = Column(Integer, primary_key=True, index=True)
    school_id = Column(Integer, ForeignKey("schools.id"))
    name = Column(String, nullable=False)


class Student(Base):
    __tablename__ = "students"
    id = Column(Integer, primary_key=True, index=True)
    classroom_id = Column(Integer, ForeignKey("classrooms.id"))
    name = Column(String, nullable=False)


class Guardian(Base):
    __tablename__ = "guardians"
    id = Column(Integer, primary_key=True, index=True)
    name = Column(String, nullable=False)
    phone = Column(String, unique=True, index=True)
    document = Column(String, nullable=True)


class StudentGuardian(Base):
    __tablename__ = "student_guardians"
    id = Column(Integer, primary_key=True, index=True)
    student_id = Column(Integer, ForeignKey("students.id"))
    guardian_id = Column(Integer, ForeignKey("guardians.id"))
    relation = Column(String, default="")
    active = Column(Boolean, default=True)


class PickupStatus(str, enum.Enum):
    PEND_SECRETARIA = "PEND_SECRETARIA"
    PEND_DIRECAO = "PEND_DIRECAO"
    APROVADA = "APROVADA"
    RECUSADA = "RECUSADA"
    EXPIRADA = "EXPIRADA"


class PickupRequest(Base):
    __tablename__ = "pickup_requests"
    id = Column(Integer, primary_key=True, index=True)
    student_id = Column(Integer, ForeignKey("students.id"))
    guardian_id = Column(Integer, ForeignKey("guardians.id"))
    eta_minutes = Column(Integer, nullable=False)
    note = Column(String, default="")
    created_at = Column(DateTime, default=datetime.utcnow)
    status = Column(Enum(PickupStatus), default=PickupStatus.PEND_SECRETARIA)
    pin_code = Column(String, nullable=False)
    qr_token = Column(String, nullable=False)


class Approval(Base):
    __tablename__ = "approvals"
    id = Column(Integer, primary_key=True, index=True)
    request_id = Column(Integer, ForeignKey("pickup_requests.id"))
    approver_role = Column(Enum(RoleEnum))
    decision = Column(String)  # APPROVE or REJECT
    reason = Column(String, default="")
    timestamp = Column(DateTime, default=datetime.utcnow)
