from fastapi import APIRouter, Depends
from sqlalchemy.orm import Session
from ..database import get_db, Base, engine
from .. import models

router = APIRouter(prefix="/seed", tags=["seed"])

@router.post("")
def seed(db: Session = Depends(get_db)):
    # cria tabelas
    Base.metadata.create_all(bind=engine)

    # evita duplicar seed
    if db.query(models.School).first():
        return {"ok": True, "msg": "Já existe seed"}

    # escola, turma, alunos, responsável
    school = models.School(name="Creche Alegria")
    db.add(school)
    db.flush()

    cls = models.Classroom(name="Maternal A", school_id=school.id)
    db.add(cls)
    db.flush()

    s1 = models.Student(name="Lucas Fonseca", classroom_id=cls.id)
    s2 = models.Student(name="Maria Silva", classroom_id=cls.id)
    db.add_all([s1, s2])

    g1 = models.Guardian(name="Sergio Fonseca", phone="+5511999999999", document="RG123")
    db.add(g1)
    db.flush()

    sg1 = models.StudentGuardian(student_id=s1.id, guardian_id=g1.id, relation="Pai", active=True)
    db.add(sg1)

    db.commit()
    return {"ok": True}
