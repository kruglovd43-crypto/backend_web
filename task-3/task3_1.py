from sqlalchemy import create_engine, Column, Integer, String
from sqlalchemy.orm import declarative_base, sessionmaker

# Подключение к базе данных SQLite
DATABASE_URL = "sqlite:///./salon_database.db"

engine = create_engine(
    DATABASE_URL,
    connect_args={"check_same_thread": False}
)

# Создание базового класса моделей
Base = declarative_base()

# Создание сессии для работы с базой данных
SessionLocal = sessionmaker(
    autocommit=False,
    autoflush=False,
    bind=engine
)


# Модель мастера
class Master(Base):
    __tablename__ = "masters"

    id = Column(Integer, primary_key=True, index=True)
    name = Column(String, nullable=False)
    specialization = Column(String, nullable=False)


# Создание таблиц в базе данных
Base.metadata.create_all(bind=engine)


# Добавление начальных мастеров, если таблица пустая
def add_initial_masters():
    db = SessionLocal()

    try:
        if db.query(Master).count() == 0:
            masters = [
                Master(
                    name="Анна",
                    specialization="Парикмахер"
                ),
                Master(
                    name="Мария",
                    specialization="Визажист"
                )
            ]

            db.add_all(masters)
            db.commit()
    finally:
        db.close()


# Добавляем начальные данные
add_initial_masters()