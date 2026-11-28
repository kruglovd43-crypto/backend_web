
from typing import Optional


class Master:
    def __init__(self, master_id: int, name: str):
        self.master_id = master_id
        self.name = name


class Service:
    def __init__(self, service_id: int, name: str, price: float):
        self.service_id = service_id
        self.name = name
        self.price = price


class Appoinment:
    def __init__(
        self,
        id: int,
        client_name: str,
        master_id: int,
        service_id: int,
        time: str
    ):
        self.id = id
        self.client_name = client_name
        self.master_id = master_id
        self.service_id = service_id
        self.time = time


MASTERS = {
    1: Master(1, "Иванов И.И."),
    2: Master(2, "Сергеев С.С."),
}

SERVICES = {
    1: Service(1, "Стрижка", 1500.0),
    2: Service(2, "Укладка", 2000.0),
}

# Список записей
appointments: list[Appoinment] = []


# Получение мастера по ID
def get_master(master_id: int) -> Optional[Master]:
    return MASTERS.get(master_id)


# Получение услуги по ID
def get_service(service_id: int) -> Optional[Service]:
    return SERVICES.get(service_id)


# Функция создания записи клиента
def create_appointment(
    client_name: str,
    master_id: int,
    service_id: int,
    time: str,
) -> Optional[Appoinment]:

    # Проверяем, заполнены ли все поля
    if not client_name or not client_name.strip():
        return None

    if not isinstance(master_id, int) or master_id <= 0:
        return None

    if not isinstance(service_id, int) or service_id <= 0:
        return None

    if not time or not time.strip():
        return None

    # Получаем мастера и услугу
    master = get_master(master_id)
    service = get_service(service_id)

    if master is None or service is None:
        return None

    # Создаём объект записи
    appointment = Appoinment(
        id=len(appointments) + 1,
        client_name=client_name.strip(),
        master_id=master.master_id,
        service_id=service.service_id,
        time=time.strip(),
    )

    # Добавляем запись в список
    appointments.append(appointment)

    return appointment


if __name__ == "__main__":

    # Создаём две записи
    first_appointment = create_appointment("Иванова А.А.", 1, 1, '10:00')
    second_appointment = create_appointment("Петрова А.А.", 1, 1, '11:00')

    print("Список записей:")

    for appointment in appointments:
        print(appointment.client_name, appointment.time)

    # Проверяем запись с незаполненным именем
    appointments.clear()

    no_correct_appointment = create_appointment("", 1, 1, '12:00')

    print(len(appointments))
