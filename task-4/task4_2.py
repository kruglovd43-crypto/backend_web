from pathlib import Path

from fastapi import FastAPI, HTTPException
from sqlalchemy import create_engine, Column, Integer, String, Float
from sqlalchemy.orm import declarative_base, sessionmaker

from task4_1 import ServiceCreate


app = FastAPI()


# Подключаем базу данных 
DB_PATH = Path(__file__).resolve().parent.parent / "salon_database.db"
DATABASE_URL = f"sqlite:///{DB_PATH}"

engine = create_engine(
    DATABASE_URL,
    connect_args={"check_same_thread": False}
)

Base = declarative_base()

SessionLocal = sessionmaker(
    autocommit=False,
    autoflush=False,
    bind=engine
)


# Модель услуги в базе данных
class Service(Base):
    __tablename__ = "services"

    id = Column(Integer, primary_key=True, index=True)
    categoryId = Column(Integer, nullable=False)
    title = Column(String(100), nullable=False)
    desc = Column(String(100), nullable=False)
    duration = Column(Integer, nullable=False)
    price = Column(Float, nullable=False)


# Создаём таблицу услуг, если её ещё нет
Base.metadata.create_all(bind=engine)


# POST /services
# Добавление новой услуги
@app.post("/services", status_code=201)
def create_service(service: ServiceCreate):

    db = SessionLocal()

    try:
        # Создаём новую услугу
        new_service = Service(
            categoryId=service.categoryId,
            title=service.title,
            desc=service.desc,
            duration=service.duration,
            price=service.price
        )

        # Добавляем услугу в базу данных
        db.add(new_service)
        db.commit()
        db.refresh(new_service)

        # Возвращаем созданную услугу
        return {
            "id": new_service.id,
            "categoryId": new_service.categoryId,
            "title": new_service.title,
            "desc": new_service.desc,
            "duration": new_service.duration,
            "price": new_service.price
        }

    finally:
        db.close()