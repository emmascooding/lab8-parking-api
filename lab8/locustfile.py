import random
from locust import HttpUser, task

class ParkingUser(HttpUser):
    @task(3)
    def compute_fee(self):
        minutes = random.randint(0, 1440)
        self.client.post("/fee", json={"minutes": minutes})

    @task(1)
    def health(self):
        self.client.get("/health")
