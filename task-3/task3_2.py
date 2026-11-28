from fastapi import FastAPI, HTTPException, Depends
from pydantic import BaseModel, ConfigDict
from sqlalchemy.orm import Session

from task3_1 import Master, SessionLocal

app = FastAPI()


# Схема ответа с информацией о мастере
class MasterResponse(BaseModel):
    id: int
    name: str
    specialization: str

    model_config = ConfigDict(from_attributes=True)


# Подключение к базе данных
def get_db():
    db = SessionLocal()

    try:
        yield db
    finally:
        db.close()


# GET /masters
# Получение списка всех мастеров
@app.get("/masters", response_model=list[MasterResponse])
def get_masters(
    specialization: str = None,
    db: Session = Depends(get_db)
):
    query = db.query(Master)

    # Фильтрация мастеров по специализации
    if specialization:
        query = query.filter(
            Master.specialization == specialization
        )

    return query.all()


# GET /masters/{master_id}
# Получение одного мастера по ID
@app.get("/masters/{master_id}", response_model=MasterResponse)
def get_master(
    master_id: int,
    db: Session = Depends(get_db)
):
    master = db.query(Master).filter(
        Master.id == master_id
    ).first()

    # Если мастер не найден, возвращаем ошибку 404
    if master is None:
        raise HTTPException(
            status_code=404,
            detail="Master not found"
        )

    return master