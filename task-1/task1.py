
from datetime import datetime, time as dt_time


class Appoinment:
    def __init__(self, appointment_id, client_name, master_id, service_id, time):
        self.id = appointment_id
        self.client_name = client_name
        self.master_id = master_id
        self.service_id = service_id
        self.time = time


appointments = []


def create_appointment(client_name, master_id, service_id, time):
    if not client_name or not client_name.strip() or not master_id or not service_id or not time:
        return None

    master = get_master(master_id)
    service = get_service(service_id)

    if master is None or service is None:
        return None

    try:
        appointment_time = datetime.strptime(time.strip(), "%H:%M").time()
    except ValueError:
        return None

    if not dt_time(8, 0) <= appointment_time <= dt_time(20, 0):
        return None

    appointment = Appoinment(
        len(appointments) + 1,
        client_name.strip(),
        master.master_id,
        service.service_id,
        time.strip()
    )

    appointments.append(appointment)
    return appointment
