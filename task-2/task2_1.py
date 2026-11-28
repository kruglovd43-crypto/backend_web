from fastapi import FastAPI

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


# Endpoint для получения списка всех категорий
@app.get("/categories")
def get_categories():
    return categories