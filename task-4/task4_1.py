from pydantic import BaseModel, Field, constr


# Модель для создания новой услуги
class ServiceCreate(BaseModel):

    # ID категории
    categoryId: int = Field(gt=0)

    # Название услуги: от 1 до 100 символов
    title: constr(strip_whitespace=True, min_length=1, max_length=100)

    # Описание услуги: от 1 до 100 символов
    desc: constr(strip_whitespace=True, min_length=1, max_length=100)

    # Продолжительность: от 30 до 180 минут
    duration: int = Field(ge=30, le=180)

    # Стоимость должна быть больше нуля
    price: float = Field(gt=0)