import requests

BASE = "http://127.0.0.1:8000"  # troque para o IP da máquina se for testar via celular na mesma rede

class API:
    def __init__(self):
        self.guardian_id = None

    def login(self, phone: str):
        r = requests.post(f"{BASE}/auth/login", json={"phone": phone})
        r.raise_for_status()
        data = r.json()
        self.guardian_id = data["guardian_id"]
        return data

    def list_students(self):
        r = requests.get(f"{BASE}/pickups/students", params={"guardian_id": self.guardian_id})
        r.raise_for_status()
        return r.json()

    def create_pickup(self, student_id: int, eta: int, note: str = ""):
        payload = {"student_id": student_id, "eta_minutes": eta, "note": note}
        r = requests.post(f"{BASE}/pickups", params={"guardian_id": self.guardian_id}, json=payload)
        r.raise_for_status()
        return r.json()

    def get_pickup(self, request_id: int):
        r = requests.get(f"{BASE}/pickups/{request_id}")
        r.raise_for_status()
        return r.json()

api = API()
