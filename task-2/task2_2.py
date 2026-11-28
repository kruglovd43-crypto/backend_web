from fastapi import FastAPI, HTTPException

app = FastAPI()

# Список категорий услуг
categories = [
    {
        "id": 1,
        "name": "Стрижки и укладки",
        "servicesCount": 5
    },
    {
        "id": 2,
        "name": "Маникюр и педикюр",
        "servicesCount": 5
    },
    {
        "id": 3,
        "name": "Брови и ресницы",
        "servicesCount": 4
    },
    {
        "id": 4,
        "name": "Спа-процедуры",
        "servicesCount": 4
    }
]


# Endpoint для получения информации об одной категории
@app.get("/categories/{category_id}")
def get_category(category_id: int):

    # Ищем категорию по её ID
    for category in categories:
        if category["id"] == category_id:
            return category

    # Если категория не найдена, возвращаем ошибку 404
    raise HTTPException(
        status_code=404,
        detail="Category not found"
    )