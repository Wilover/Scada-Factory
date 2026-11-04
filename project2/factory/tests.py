from django.test import TestCase
from django.urls import reverse

from .models import ProductionLine, Sensor, SensorData


class SensorLatestDataAPITests(TestCase):
    def setUp(self):
        line = ProductionLine.objects.create(name="Test line")
        self.sensor = Sensor.objects.create(
            line=line, name="Temperature", type="t", unit="t"
        )
        self.url = reverse("factory:api-sensor-data")

    def test_unknown_sensor_returns_404(self):
        response = self.client.get(self.url, {"sensor_id": self.sensor.pk + 1})
        self.assertEqual(response.status_code, 404)
        self.assertIn("detail", response.json())

    def test_invalid_sensor_id_returns_404(self):
        response = self.client.get(self.url, {"sensor_id": "invalid"})
        self.assertEqual(response.status_code, 404)

    def test_missing_sensor_id_returns_404(self):
        response = self.client.get(self.url)
        self.assertEqual(response.status_code, 404)

    def test_existing_sensor_returns_latest_30_readings_in_time_order(self):
        for value in range(35):
            SensorData.objects.create(sensor=self.sensor, value=value)
        response = self.client.get(self.url, {"sensor_id": self.sensor.pk})
        self.assertEqual(response.status_code, 200)
        self.assertEqual(
            [reading["value"] for reading in response.json()], list(range(5, 35))
        )

    def test_sensor_without_readings_returns_empty_list(self):
        response = self.client.get(self.url, {"sensor_id": self.sensor.pk})
        self.assertEqual(response.status_code, 200)
        self.assertEqual(response.json(), [])
